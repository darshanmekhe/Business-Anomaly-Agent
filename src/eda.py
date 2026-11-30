
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load cleaned dataset
df = pd.read_csv("data/processed/cleaned_business_data.csv")

df["Date"] = pd.to_datetime(df["Date"])

# Create reports folder
os.makedirs("reports", exist_ok=True)

# -------------------------------
# 1. BUSINESS PERFORMANCE SUMMARY
# -------------------------------

total_revenue = df["Revenue"].sum()
average_revenue = df["Revenue"].mean()
total_orders = df["Orders"].sum()
average_conversion = df["Conversion_Rate"].mean()
total_traffic = df["Traffic"].sum()
total_refunds = df["Refunds"].sum()

print("\n========== BUSINESS PERFORMANCE ==========")

print(f"Total Revenue: Rs. {total_revenue:,.2f}")
print(f"Average Daily Revenue: Rs. {average_revenue:,.2f}")
print(f"Total Orders: {total_orders:,.0f}")
print(f"Average Conversion Rate: {average_conversion:.2f}%")
print(f"Total Website Traffic: {total_traffic:,.0f}")
print(f"Total Refunds: {total_refunds:,.0f}")

# -------------------------------
# 2. REVENUE TREND
# -------------------------------

plt.figure(figsize=(12, 5))

plt.plot(df["Date"], df["Revenue"], label="Revenue")

plt.title("Daily Revenue Trend")
plt.xlabel("Date")
plt.ylabel("Revenue (Rs.)")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("reports/revenue_trend.png")
plt.show()

# -------------------------------
# 3. ORDERS TREND
# -------------------------------

plt.figure(figsize=(12, 5))

plt.plot(df["Date"], df["Orders"], label="Orders")

plt.title("Daily Orders Trend")
plt.xlabel("Date")
plt.ylabel("Number of Orders")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("reports/orders_trend.png")
plt.show()

# -------------------------------
# 4. REFUNDS TREND
# -------------------------------

plt.figure(figsize=(12, 5))

plt.plot(df["Date"], df["Refunds"], label="Refunds")

plt.title("Daily Refunds Trend")
plt.xlabel("Date")
plt.ylabel("Number of Refunds")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("reports/refunds_trend.png")
plt.show()

print("\nEDA Completed Successfully!")
print("Charts saved inside reports folder.")
