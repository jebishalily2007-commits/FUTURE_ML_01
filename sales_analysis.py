
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "outputs" / "reports"
CHART_DIR = BASE_DIR / "outputs" / "charts"

CHART_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 55)
print("       SMARTRETAIL AI - SALES ANALYSIS")
print("=" * 55)

df = pd.read_csv(
    REPORT_DIR / "cleaned_retail.csv",
    parse_dates=["InvoiceDate"],
    dtype={"InvoiceNo": str, "StockCode": str},
    low_memory=False
)

daily = pd.read_csv(
    REPORT_DIR / "daily_sales.csv",
    parse_dates=["Date"]
)


df["Month"] = df["InvoiceDate"].dt.to_period("M")

monthly_sales = (
    df.groupby("Month")["Revenue"]
    .sum()
    .reset_index()
)

monthly_sales["Month"] = monthly_sales["Month"].astype(str)

monthly_sales.to_csv(
    REPORT_DIR / "monthly_sales.csv",
    index=False
)


top_products = (
    df.groupby("Description")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

top_products.to_csv(
    REPORT_DIR / "top_products.csv",
    index=False
)

country_sales = (
    df.groupby("Country")["Revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

country_sales.to_csv(
    REPORT_DIR / "country_sales.csv",
    index=False
)


sns.set_theme(style="whitegrid")

plt.figure(figsize=(13, 5))
plt.plot(
    daily["Date"],
    daily["Total_Sales"],
    linewidth=1.5
)
plt.title("Daily Retail Sales Trend")
plt.xlabel("Date")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(CHART_DIR / "daily_sales_trend.png", dpi=300)
plt.close()


plt.figure(figsize=(12, 5))
sns.barplot(
    data=monthly_sales,
    x="Month",
    y="Revenue"
)
plt.title("Monthly Sales Performance")
plt.xlabel("Month")
plt.ylabel("Revenue (£)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(CHART_DIR / "monthly_sales.png", dpi=300)
plt.close()


plt.figure(figsize=(12, 6))
sns.barplot(
    data=top_products,
    x="Revenue",
    y="Description"
)
plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(CHART_DIR / "top_products.png", dpi=300)
plt.close()


plt.figure(figsize=(12, 6))
sns.barplot(
    data=country_sales,
    x="Revenue",
    y="Country"
)
plt.title("Top 10 Countries by Revenue")
plt.xlabel("Revenue (£)")
plt.ylabel("Country")
plt.tight_layout()
plt.savefig(CHART_DIR / "country_sales.png", dpi=300)
plt.close()

print("\n--- MONTHLY SALES ---")
print(monthly_sales.to_string(index=False))

print("\n--- TOP 5 PRODUCTS ---")
print(top_products.head().to_string(index=False))

print("\n--- TOP 5 COUNTRIES ---")
print(country_sales.head().to_string(index=False))

print("\n[SUCCESS] Sales analysis completed!")
print("Charts saved in:", CHART_DIR)
print("Reports saved in:", REPORT_DIR)

print("=" * 55)
