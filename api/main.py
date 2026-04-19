import pandas as pd
from logger import load_data
from pipeline.train import train_model
from pipeline.forecast import generate_forecast
from pipeline.inventory_pipeline import compute_inventory


def main():

    print("🔹 Loading Data...")
    df = load_data("data/raw_sales.csv")

    print("🔹 Training Model...")
    model, features = train_model(df)

    print("🔹 Generating Forecast...")
    forecast = generate_forecast(model, df, features)

    print("🔹 Running Inventory Optimization...")
    inventory_report = compute_inventory(forecast)

    print("\n✅ FINAL INVENTORY OUTPUT")
    print(inventory_report.head())

    inventory_report.to_csv("data/inventory_output.csv", index=False)
    print("✅ Saved output to data/inventory_output.csv")


if __name__ == "__main__":
    main()