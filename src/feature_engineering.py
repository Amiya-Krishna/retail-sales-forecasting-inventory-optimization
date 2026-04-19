import pandas as pd

def build_features(df: pd.DataFrame):

    print("⚙️ Creating features...")

    df = df.copy()

    # Ensure datetime
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Sort properly (VERY IMPORTANT)
    df = df.sort_values(["item_id", "date"])

    # -----------------------
    # Time-based features
    # -----------------------
    df["day"] = df["date"].dt.day
    df["month"] = df["date"].dt.month
    df["year"] = df["date"].dt.year
    df["dayofweek"] = df["date"].dt.dayofweek

    # -----------------------
    # Lag Features
    # -----------------------
    df["lag_1"] = df.groupby("item_id")["qty_sold"].shift(1)

    # -----------------------
    # Rolling Features
    # -----------------------
    df["rolling_mean_3"] = (
        df.groupby("item_id")["qty_sold"]
        .shift(1)
        .rolling(window=3)
        .mean()
        .reset_index(level=0, drop=True)
    )

    # -----------------------
    # Handle NA (from lag/rolling)
    # -----------------------
    before = df.shape[0]
    df = df.dropna()
    after = df.shape[0]

    print(f"⚠️ Dropped {before - after} rows due to lag/rolling")

    # -----------------------
    # Features & Target
    # -----------------------
    feature_cols = [
        "day", "month", "year", "dayofweek",
        "lag_1", "rolling_mean_3"
    ]

    X = df[feature_cols]
    y = df["qty_sold"]

    print("✅ Feature engineering completed")

    return X, y, feature_cols, df