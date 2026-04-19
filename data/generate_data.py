import pandas as pd
import numpy as np

dates = pd.date_range(start="2024-01-01", periods=200)

data = []

for item in range(5):
    sales = np.random.randint(20, 100, size=len(dates))

    for i, date in enumerate(dates):
        data.append([item, date, sales[i]])

df = pd.DataFrame(data, columns=["item_id", "date", "sales"])

df.to_csv("data/raw_sales.csv", index=False)

print("Dataset created")