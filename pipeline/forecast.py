import pandas as pd
from src.feature_engineering import build_features

def generate_forecast(model, df, features):

    print("📈 Generating forecast...")

    # Recreate features
    X, y, feature_cols, df_fe = build_features(df)

    # Ensure same feature order
    X = X[features]

    # Predict
    predictions = model.predict(X)

    # Create result dataframe
    result_df = df_fe.copy()
    result_df["forecast"] = predictions

    print("✅ Forecast generated")

    return result_df[["item_id", "date", "qty_sold", "forecast"]]