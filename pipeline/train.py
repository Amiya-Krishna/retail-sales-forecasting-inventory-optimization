import pandas as pd
from sklearn.ensemble import RandomForestRegressor

from src.feature_engineering import build_features


def train_model(df):

    print("🤖 Training model...")

    # Use SAME feature pipeline
    X, y, feature_cols, df_fe = build_features(df)

    # Train model
    model = RandomForestRegressor(
        n_estimators=100,
        max_depth=10,
        random_state=42,
        n_jobs=-1
    )

    model.fit(X, y)

    print("✅ Model trained successfully")

    return model, feature_cols