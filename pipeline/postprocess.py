import pandas as pd

def latest_forecast_per_item(df, horizon=7):
    df = df.sort_values(["item_id", "date"])
    return (df.groupby("item_id")
              .tail(horizon)
              .reset_index(drop=True))