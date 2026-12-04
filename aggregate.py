# Reflection Questions:
# 1. I think my charts clearly show their main findings through their titles, labels, and chart types. They make it easy to compare revenue and understand the trends in the data.
# 2a. Chart 1 – Revenue by Region: The South region drove $605,454.95 in revenue, which was approximately 60.8% above the average regional revenue of $470,758.98.
# 2b. Chart 2 – Monthly Revenue: December generated $199,684.11 in revenue, which was approximately 26.5% above the average monthly revenue of $157,883.43.
# 2c. Chart 3 – Order Distribution: The average order revenue was $409.32, compared to a median of $144.99. This shows that a smaller number of high-value orders increased the average.
# 3. The most difficult part of this lab was understanding how to group and aggregate the data and then turn the results into charts. I also had to learn how to use different visualization libraries, including Matplotlib and Seaborn. Overall, this lab helped me become more comfortable working with data, identifying important findings, and presenting them visually. I think the capstone will be easier now that I have practiced this process.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# EXERCISE 1

# Business Question:Which region generates the highest total revenue?


df = pd.read_csv("data/clean_sales.csv")


revenue_by_region = df.groupby("region")["revenue"].sum().reset_index()


revenue_by_region = revenue_by_region.sort_values("revenue", ascending=False)


print("TOTAL REVENUE BY REGION:")
print(revenue_by_region)


top_region = revenue_by_region.iloc[0]

print(
    f"{top_region['region']} generated "
    f"${top_region['revenue']:,.2f} in revenue, "
    "the highest of all regions."
)


plt.figure(figsize=(9, 5))
plt.bar(
    revenue_by_region["region"],
    revenue_by_region["revenue"],
    color="steelblue"
)

plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()


plt.savefig("charts/q1_revenue_by_region.png")

plt.show()

# EXERCISE 2

# Business Question: Which months generate the most and least revenue?
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")


df["month"] = df["order_date"].dt.month


monthly_revenue = df.groupby("month")["revenue"].sum()


monthly_revenue = monthly_revenue.reindex(range(1, 13), fill_value=0)


average_revenue = monthly_revenue.mean()
peak_month = monthly_revenue.idxmax()
peak_revenue = monthly_revenue.max()


percentage_above = ((peak_revenue - average_revenue) / average_revenue) * 100


print("\nMONTHLY REVENUE:")
print(monthly_revenue)

print(
    f"Month {peak_month} had the highest revenue "
    f"at ${peak_revenue:,.2f}, which is "
    f"{percentage_above:.2f}% above the monthly average."
)


plt.figure(figsize=(10, 5))
plt.plot(
    range(1, 13),
    monthly_revenue,
    marker="o",
    linestyle="-"
)

plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Total Revenue ($)")
plt.xticks(range(1, 13))

plt.tight_layout()


plt.savefig("charts/q2_monthly_trend.png")

plt.show()

# EXERCISE 3

# Business Question: How are individual order revenues distributed?
mean_order = df["revenue"].mean()
median_order = df["revenue"].median()


print("\nORDER SIZE DISTRIBUTION:")
print(f"Mean order size: ${mean_order:,.2f}")
print(f"Median order size: ${median_order:,.2f}")


plt.figure(figsize=(9, 5))

plt.hist(df["revenue"], bins=20, edgecolor="black")

plt.title("Distribution of Order Sizes")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")

plt.tight_layout()

# Save chart
plt.savefig("charts/q3_order_distribution.png")

plt.show()


# EXERCISE 4

# Business Question: What category makes the most money out of all of them?


category_revenue = df.groupby("product_category")["revenue"].sum().reset_index()


category_revenue = category_revenue.sort_values("revenue", ascending=False)


print("\nTOTAL REVENUE BY PRODUCT CATEGORY:")
print(category_revenue)


top_category = category_revenue.iloc[0]

print(
    f"{top_category['product_category']} generated "
    f"${top_category['revenue']:,.2f} in revenue, "
    "the highest of all categories."
)

# A bar chart is appropriate because it makes comparing total revenue across different product categories easy.

plt.figure(figsize=(10, 5))

plt.bar(
    category_revenue["product_category"],
    category_revenue["revenue"],
    color="steelblue"
)

plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()


plt.savefig("charts/q4_custom.png")

plt.show()

# EXERCISE 5

# Business Question: Which product category generates the highest total revenue?
plt.figure(figsize=(9, 5))

sns.barplot(
    data=revenue_by_region,
    x="region",
    y="revenue",
    order=revenue_by_region["region"]
)

plt.title("Total Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")

plt.tight_layout()
plt.savefig("charts/q5_seaborn.png")
plt.show()

# EXERCISE 6

# Business Question: Which region generates the highest total revenue?

region_stats = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "nunique")
).reset_index()

region_stats["average_order_value"] = (
    region_stats["total_revenue"] / region_stats["order_count"]
)

print("\nExercise 6: Revenue and Orders by Region")
print(region_stats)

# South had the most orders with 1,465 and the highest total revenue.
# North had the highest average order value at $453.99.
# East had the lowest average order value at $343.55.
