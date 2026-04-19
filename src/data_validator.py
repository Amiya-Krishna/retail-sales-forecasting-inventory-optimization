import pandas as pd

def validate_data(df):

    print("🔍 Validating data...")

    # Required columns
    required_cols = ["item_id", "date", "qty_sold"]
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"❌ Missing column: {col}")

    # Convert date safely
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Drop invalid dates
    df = df.dropna(subset=["date"])

    # Handle missing qty_sold
    if df["qty_sold"].isnull().sum() > 0:
        print("⚠️ Found missing qty_sold, filling with 0")
        df["qty_sold"] = df["qty_sold"].fillna(0)

    # Remove negative sales
    if (df["qty_sold"] < 0).any():
        print("⚠️ Removing negative sales rows")
        df = df[df["qty_sold"] >= 0]

    print("✅ Data validation completed")

    return df