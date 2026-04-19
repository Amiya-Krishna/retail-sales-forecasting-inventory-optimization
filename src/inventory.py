import pandas as pd
import numpy as np

def compute_inventory(forecast_df, lead_time=7, service_level=1.65):

    print("📦 Running inventory optimization...")

    df = forecast_df.copy()

    # ---------------------------
    # Simulate on-hand stock (for demo)
    # ---------------------------
    if "on_hand" not in df.columns:
        np.random.seed(42)
        df["on_hand"] = np.random.randint(50, 150, size=len(df))

    # ---------------------------
    # Demand variability (std)
    # ---------------------------
    df["demand_std"] = df.groupby("item_id")["qty_sold"].transform(
        lambda x: x.rolling(7).std()
    )

    df["demand_std"] = df["demand_std"].fillna(0)

    # ---------------------------
    # Safety Stock (REALISTIC)
    # ---------------------------
    df["safety_stock"] = service_level * df["demand_std"] * np.sqrt(lead_time)

    # ---------------------------
    # Reorder Point (ROP)
    # ---------------------------
    df["reorder_point"] = (
        df["forecast"] * lead_time + df["safety_stock"]
    )

    # ---------------------------
    # Recommended Order Quantity
    # ---------------------------
    df["recommended_order"] = df["reorder_point"] - df["on_hand"]
    df["recommended_order"] = df["recommended_order"].apply(lambda x: max(x, 0))

    print("✅ Inventory optimization completed")

    return df