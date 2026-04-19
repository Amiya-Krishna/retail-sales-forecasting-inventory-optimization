import sys
import os

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from src.data_loader import load_data
from src.data_validator import validate_data
from src.inventory import compute_inventory
from src.visualization import plot_forecast

from pipeline.train import train_model
from pipeline.forecast import generate_forecast


def main():

    try:
        if not os.path.exists("outputs"):
            os.makedirs("outputs")

        # 1. Load Data
        print("🔹 Loading Data...")
        df = load_data("data/raw_sales.csv")

        # 2. Validate Data
        print("🔹 Validating Data...")
        validate_data(df)

        # 3. Train Model
        print("🔹 Training Model...")
        model, features = train_model(df)

        # 4. Generate Forecast
        print("🔹 Generating Forecast...")
        forecast_df = generate_forecast(model, df, features)

        # ✅ IMPORTANT: PLOT MUST BE HERE
        plot_forecast(forecast_df, forecast_df["forecast"].tail(10).values)

        # 5. Inventory Optimization
        print("🔹 Running Inventory Optimization...")
        inventory_df = compute_inventory(forecast_df)

        # 6. Save Outputs
        forecast_df.to_csv("outputs/forecast.csv", index=False)
        inventory_df.to_csv("outputs/inventory.csv", index=False)

        print("✅ Pipeline Completed Successfully!")

    except Exception as e:
        print("❌ Pipeline failed:", e)


if __name__ == "__main__":
    main()