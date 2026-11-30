
import pandas as pd
from pathlib import Path

# Load dataset
input_path = "data/raw/business_data.csv"

df = pd.read_csv(input_path)

print("Original Dataset Shape:", df.shape)

# 1. Convert Date column
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# 2. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Remove duplicate records
df = df.drop_duplicates()

# 4. Handle missing values
numeric_columns = df.select_dtypes(include="number").columns

for col in numeric_columns:
    df[col] = df[col].fillna(df[col].median())

# Remove rows with invalid dates
df = df.dropna(subset=["Date"])

# 5. Check invalid negative values
value_columns = [
    "Revenue", "Orders", "Traffic",
    "Cost", "Refunds"
]

for col in value_columns:
    median_value = df[col].median()

    df[col] = df[col].astype(float)

    df.loc[df[col] < 0, col] = median_value

# 6. Recalculate conversion rate
df["Conversion_Rate"] = (
    df["Orders"] / df["Traffic"].replace(0, pd.NA) * 100
).round(2)

# 7. Sort data by date
df = df.sort_values("Date")

# 8. Save cleaned dataset
output_path = Path("data/processed/cleaned_business_data.csv")
output_path.parent.mkdir(parents=True, exist_ok=True)

df.to_csv(output_path, index=False)

print("\nData Cleaning Completed!")
print("Cleaned Dataset Shape:", df.shape)
print("Saved at:", output_path)
