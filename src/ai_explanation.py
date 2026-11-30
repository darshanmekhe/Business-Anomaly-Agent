
import pandas as pd
from pathlib import Path

# Load anomaly report
input_path = "reports/anomaly_report.csv"

df = pd.read_csv(input_path)

# Business explanations
explanations = {
    "Revenue": {
        "Increased": "Revenue increased significantly. This may indicate improved sales performance.",
        "Decreased": "Revenue decreased significantly. This may indicate reduced sales activity."
    },

    "Orders": {
        "Increased": "Orders increased considerably. This may indicate higher customer demand.",
        "Decreased": "Orders decreased considerably. This may indicate reduced customer demand."
    },

    "Traffic": {
        "Increased": "Website traffic increased significantly. Investigate the source of additional visitors.",
        "Decreased": "Website traffic decreased significantly. This may indicate reduced website reach."
    },

    "Cost": {
        "Increased": "Business costs increased significantly. Review expenses and operational spending.",
        "Decreased": "Business costs decreased significantly. Review whether cost reductions are sustainable."
    },

    "Refunds": {
        "Increased": "Refunds increased significantly. Investigate product quality and customer complaints.",
        "Decreased": "Refunds decreased significantly. This may indicate improved customer satisfaction."
    },

    "Conversion_Rate": {
        "Increased": "Conversion rate increased significantly. This may indicate improved website effectiveness.",
        "Decreased": "Conversion rate decreased significantly. Review website performance and customer experience."
    }
}

# Function to assign severity
def get_severity(z_score):

    z = abs(z_score)

    if z >= 5:
        return "Critical"

    elif z >= 3:
        return "High"

    else:
        return "Medium"


# Function to calculate percentage change
def calculate_change(actual, expected):

    if expected == 0:
        return 0

    return ((actual - expected) / abs(expected)) * 100


# Generate explanations
df["Percentage_Change"] = df.apply(
    lambda row: round(
        calculate_change(
            row["Actual_Value"],
            row["Expected_Value"]
        ), 2
    ),
    axis=1
)

df["Severity"] = df["Z_Score"].apply(get_severity)

df["Business_Explanation"] = df.apply(
    lambda row: explanations[row["Metric"]][row["Direction"]],
    axis=1
)

# Generate complete summary
df["AI_Summary"] = df.apply(
    lambda row: (
        f"{row['Metric']} {row['Direction'].lower()} by "
        f"{abs(row['Percentage_Change']):.2f}% compared "
        f"with its expected value. "
        f"{row['Business_Explanation']} "
        f"Severity: {row['Severity']}."
    ),
    axis=1
)

# Save report
output_path = Path("reports/business_anomaly_explanations.csv")

df.to_csv(output_path, index=False)

# Display results
print("\n========== BUSINESS ANOMALY EXPLANATIONS ==========")

for _, row in df.iterrows():

    print("\nDate:", row["Date"])
    print("Metric:", row["Metric"])
    print("Severity:", row["Severity"])
    print("Percentage Change:", row["Percentage_Change"], "%")
    print("Explanation:", row["AI_Summary"])

print("\nExplanation Engine Completed Successfully!")
print("Report saved at:", output_path)
