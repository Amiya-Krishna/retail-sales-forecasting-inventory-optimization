from fastapi import FastAPI
import joblib
import pandas as pd
from pydantic import BaseModel

from src.inventory import compute_inventory

# ---------------- APP ----------------
app = FastAPI(title="Retail Forecast API")

# ---------------- LOAD ARTIFACTS ----------------
model = joblib.load("models/model.pkl")
features = joblib.load("models/features.pkl")

forecast_df = pd.read_csv("outputs/forecast.csv")
inventory_df = pd.read_csv("outputs/inventory.csv")

# ---------------- INPUT SCHEMA ----------------
class SalesInput(BaseModel):
    item_id: int
    qty_sold: float
    lag_1: float

# ---------------- ROUTES ----------------
@app.get("/")
def home():
    return {"status": "API running 🚀"}

# ---------- BATCH FORECAST ----------
@app.get("/forecast/{item_id}")
def get_forecast(item_id: int):
    data = forecast_df[forecast_df["item_id"] == item_id]
    return data.to_dict("records")

# ---------- INVENTORY ----------
@app.get("/inventory/{item_id}")
def get_inventory(item_id: int):
    data = inventory_df[inventory_df["item_id"] == item_id]
    return data.to_dict("records")

# ---------- REAL-TIME PREDICT ----------
@app.post("/predict")
def predict(data: SalesInput):

    # Convert input to DataFrame
    df = pd.DataFrame([data.dict()])

    # Only use required features
    X = df[features]

    # Prediction
    forecast = model.predict(X)

    # Inventory calculation
    result = compute_inventory(
        pd.DataFrame({"forecast": forecast}),
        on_hand=100,
        lead_time=7
    )

    return {
        "forecast": float(forecast[0]),
        "inventory": result.to_dict("records")
    }