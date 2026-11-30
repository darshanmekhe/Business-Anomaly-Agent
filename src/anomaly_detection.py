
import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
from pathlib import Path

# Load cleaned dataset
df = pd.read_csv("data/processed/cleaned_business_data.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Create reports directory
Path("reports").mkdir(exist_ok=True)

# Metrics to monitor
metrics = [
    "Revenue",
    "Orders",
    "Traffic",
    "Cost",
    "Refunds",
    "Conversion_Rate"
]

# ---------------------------------
# 1. MOVING AVERAGE AND Z-SCORE
# ---------------------------------

anomaly_records = []

for metric in metrics:

    # Calculate baseline using previous 14 days
    rolling_mean = (
        df[metric]
        .shift(1)
        .rolling(window=14, min_periods=7)
        .mean()
    )

    rolling_std = (
        df[metric]
        .shift(1)
        .rolling(window=14, min_periods=7)
        .std()
    )

    # Calculate Z-score against historical baseline
    z_score = (df[metric] - rolling_mean) / rolling_std.replace(0, np.nan)

    # Detect unusual values
    anomaly = z_score.abs() > 3.0

    df[f"{metric}_ZScore"] = z_score.round(2)
    df[f"{metric}_Anomaly"] = anomaly.fillna(False)

    # Store detected anomalies
    for index in df.index[anomaly.fillna(False)]:

        direction = (
            "Increased"
            if df.loc[index, metric] > rolling_mean.loc[index]
            else "Decreased"
        )

        anomaly_records.append({
            "Date": df.loc[index, "Date"],
            "Metric": metric,
            "Actual_Value": df.loc[index, metric],
            "Expected_Value": round(rolling_mean.loc[index], 2),
            "Z_Score": round(z_score.loc[index], 2),
            "Direction": direction,
            "Detection_Method": "Rolling Z-Score"
        })

# ---------------------------------
# 2. ISOLATION FOREST
# ---------------------------------

# Select numerical features
X = df[metrics].copy()

# Standardize data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train Isolation Forest
model = IsolationForest(
    contamination=0.03,
    random_state=42
)

predictions = model.fit_predict(X_scaled)

# -1 means anomaly, 1 means normal
df["ML_Anomaly"] = predictions == -1

# ---------------------------------
# 3. COMBINE RESULTS
# ---------------------------------

anomaly_columns = [f"{metric}_Anomaly" for metric in metrics]

df["Statistical_Anomaly"] = df[anomaly_columns].any(axis=1)

df["Final_Anomaly"] = (
    df["Statistical_Anomaly"] | df["ML_Anomaly"]
)

# ---------------------------------
# 4. SAVE ANOMALY REPORT
# ---------------------------------

report = pd.DataFrame(anomaly_records)

report_path = "reports/anomaly_report.csv"
report.to_csv(report_path, index=False)

df.to_csv(
    "data/processed/business_data_with_anomalies.csv",
    index=False
)

# ---------------------------------
# 5. DISPLAY RESULTS
# ---------------------------------

print("\n========== ANOMALY DETECTION RESULTS ==========")

print("\nStatistical anomalies detected:")

if not report.empty:
    print(report.to_string(index=False))
else:
    print("No statistical anomalies detected.")

print("\nMachine Learning anomalies:",
      df["ML_Anomaly"].sum())

print("\nTotal dates flagged:",
      df["Final_Anomaly"].sum())

print("\nAnomaly detection completed successfully!")

print("Detailed report saved at:", report_path)
