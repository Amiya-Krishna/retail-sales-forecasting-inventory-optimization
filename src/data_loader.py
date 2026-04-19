import pandas as pd
import os

def load_data(path):
    df = pd.read_csv(path)

    # Rename common alternatives
    if "sales" in df.columns:
        df.rename(columns={"sales": "qty_sold"}, inplace=True)
    if "quantity" in df.columns:
        df.rename(columns={"quantity": "qty_sold"}, inplace=True)

    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    print(f"Columns: {df.columns}")
    return df