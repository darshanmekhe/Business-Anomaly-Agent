
import pandas as pd
import numpy as np
from pathlib import Path

# Generate 180 days of business data
np.random.seed(42)

dates = pd.date_range(start="2026-01-01", periods=180)

data = {
    "Date": dates,
    "Revenue": np.random.normal(50000, 5000, 180),
    "Orders": np.random.normal(500, 50, 180),
    "Traffic": np.random.normal(10000, 1000, 180),
    "Cost": np.random.normal(15000, 2000, 180),
    "Refunds": np.random.normal(20, 5, 180)
}

df = pd.DataFrame(data)

# Ensure values are realistic integers
for col in ["Revenue", "Orders", "Traffic", "Cost", "Refunds"]:
    df[col] = df[col].round().astype(int)

# Calculate conversion rate
df["Conversion_Rate"] = (
    df["Orders"] / df["Traffic"] * 100
).round(2)

# Introduce artificial anomalies
df.loc[30, "Revenue"] = 20000
df.loc[60, "Refunds"] = 100
df.loc[90, "Orders"] = 200
df.loc[120, "Cost"] = 35000

# Create data directory if it doesn't exist
output_path = Path("data/raw/business_data.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

# Save dataset
df.to_csv(output_path, index=False)

print("Dataset created successfully!")
print("\nFirst 5 records:")
print(df.head())

print("\nDataset shape:", df.shape)
print("\nDataset saved at:", output_path)
