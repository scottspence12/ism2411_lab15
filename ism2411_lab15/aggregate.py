import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

import os
os.makedirs("charts", exist_ok=True)
df = pd.read_csv("data/cleaned_sales.csv")

df["order_date"] = pd.to_datetime(df["order_date"])

# Exercise 1

q1_df = df.groupby("region")["revenue"].sum().reset_index()
q1_df = q1_df.sort_values(by="revenue", ascending=False)


plt.figure(figsize=(8, 5))
plt.bar(q1_df["region"], q1_df["revenue"], color="skyblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q1_revenue_by_region.png", bbox_inches="tight")
plt.close()

top_region = q1_df.iloc[0]["region"]
top_revenue = q1_df.iloc[0]["revenue"]
print(f"Q1: The top region is {top_region} with ${top_revenue:,.2f} in revenue.")

# Exercise 2

df["month"] = df["order_date"].dt.month
q2_df = df.groupby("month")["revenue"].sum().reset_index()


plt.figure(figsize=(10, 5))
plt.plot(q2_df["month"], q2_df["revenue"], marker="o", color="b", linestyle="-")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.grid(True, linestyle="--", alpha=0.6)
plt.savefig("charts/q2_monthly_trend.png", bbox_inches="tight")
plt.close()

peak_row = q2_df.loc[q2_df["revenue"].idxmax()]
avg_monthly = q2_df["revenue"].mean()
pct_above_avg = ((peak_row["revenue"] - avg_monthly) / avg_monthly) * 100
print(f"Q2: Peak month was Month {int(peak_row['month'])} generating ${peak_row['revenue']:,.2f}, which is {pct_above_avg:.1f}% above the monthly average.")

# Exercise 3

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="purple", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Frequency")
plt.savefig("charts/q3_order_distribution.png", bbox_inches="tight")
plt.close()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()
print(f"Q3: Median order size is ${median_order:,.2f} and Mean order size is ${mean_order:,.2f}.")

# Exercise 4

q4_df = df.groupby("product_category")["revenue"].sum().reset_index().sort_values(by="revenue", ascending=False)

plt.figure(figsize=(9, 5))
sns.barplot(data=q4_df, x="product_category", y="revenue", hue="product_category", palette="viridis", legend=False)
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q4_custom.png", bbox_inches="tight")
plt.close()

# Ex 6

region_agg = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
).reset_index()


region_agg["avg_order_value"] = region_agg["total_revenue"] / region_agg["order_count"]
print("\n--- Region Aggregations ---")
print(region_agg)

max_orders_region = region_agg.loc[region_agg["order_count"].idxmax()]["region"]
highest_aov_region = region_agg.loc[region_agg["avg_order_value"].idxmax()]["region"]
print(f"Region with most orders: {max_orders_region}")
print(f"Region with highest Average Order Value (AOV): {highest_aov_region}")