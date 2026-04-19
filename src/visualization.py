import matplotlib.pyplot as plt
import pandas as pd
import os

def plot_forecast(df, forecast):

    print("📊 Generating forecast plot...")

    # Ensure output folder exists
    if not os.path.exists("outputs"):
        os.makedirs("outputs")

    # Sort data
    df = df.sort_values("date")

    plt.figure(figsize=(10, 5))

    # Plot last 50 actual values
    actual = df.tail(50)
    plt.plot(actual["date"], actual["qty_sold"], label="Actual")

    # Create future dates for forecast
    last_date = df["date"].max()
    forecast_dates = pd.date_range(
        start=last_date,
        periods=len(forecast)+1,
        freq="D"
    )[1:]

    # Plot forecast
    plt.plot(forecast_dates, forecast, label="Forecast")

    # Styling
    plt.title("Sales Forecast vs Actual")
    plt.xlabel("Date")
    plt.ylabel("Sales")
    plt.legend()
    plt.grid()

    # Save plot
    filepath = "outputs/forecast_plot.png"
    plt.savefig(filepath)
    plt.close()

    print(f"✅ Plot saved at {filepath}")