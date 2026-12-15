
from pathlib import Path
import pandas as pd

# =====================================================
# SMARTRETAIL AI - BUSINESS INSIGHTS & RECOMMENDATIONS
# =====================================================

BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "outputs" / "reports"

print("=" * 65)
print("       SMARTRETAIL AI - BUSINESS INSIGHTS")
print("=" * 65)

# -----------------------------------------------------
# 1. LOAD DATA
# -----------------------------------------------------

daily = pd.read_csv(
    REPORT_DIR / "daily_sales.csv",
    parse_dates=["Date"]
)

products = pd.read_csv(
    REPORT_DIR / "top_products.csv"
)

monthly = pd.read_csv(
    REPORT_DIR / "monthly_sales.csv"
)

forecast = pd.read_csv(
    REPORT_DIR / "next_30_days_forecast.csv",
    parse_dates=["Date"]
)


# -----------------------------------------------------
# 2. COLUMN DETECTION
# -----------------------------------------------------

def find_column(data, possible_names):
    for name in possible_names:
        if name in data.columns:
            return name

    raise ValueError(
        f"Required column not found. Available columns: {list(data.columns)}"
    )


product_name_col = find_column(
    products,
    ["Description", "Product", "ProductName"]
)

product_sales_col = find_column(
    products,
    ["Revenue", "Total_Sales", "Sales"]
)

monthly_sales_col = find_column(
    monthly,
    ["Total_Sales", "Revenue", "Sales"]
)

forecast_sales_col = find_column(
    forecast,
    [
        "Forecasted_Sales",
        "Forecast_Sales",
        "Predicted_Sales",
        "Forecast"
    ]
)


# -----------------------------------------------------
# 3. OVERALL SALES PERFORMANCE
# -----------------------------------------------------

total_sales = daily["Total_Sales"].sum()

average_daily_sales = daily["Total_Sales"].mean()

best_day = daily.loc[
    daily["Total_Sales"].idxmax()
]

lowest_day = daily.loc[
    daily["Total_Sales"].idxmin()
]


# -----------------------------------------------------
# 4. PRODUCT PERFORMANCE
# -----------------------------------------------------

top_product = products.loc[
    products[product_sales_col].idxmax()
]

lowest_product = products.loc[
    products[product_sales_col].idxmin()
]


# -----------------------------------------------------
# 5. MONTHLY SALES PERFORMANCE
# -----------------------------------------------------

best_month = monthly.loc[
    monthly[monthly_sales_col].idxmax()
]

lowest_month = monthly.loc[
    monthly[monthly_sales_col].idxmin()
]


# -----------------------------------------------------
# 6. 30-DAY FORECAST ANALYSIS
# -----------------------------------------------------

forecast_total = forecast[forecast_sales_col].sum()

forecast_average = forecast[forecast_sales_col].mean()

highest_forecast_day = forecast.loc[
    forecast[forecast_sales_col].idxmax()
]

lowest_forecast_day = forecast.loc[
    forecast[forecast_sales_col].idxmin()
]


# -----------------------------------------------------
# 7. BUSINESS INSIGHTS
# -----------------------------------------------------

recommendations = [

    {
        "Area": "Inventory Management",
        "Insight": "Historical sales patterns help estimate product demand.",
        "Recommendation": "Prioritize consistently high-selling products during stock planning."
    },

    {
        "Area": "Top Product",
        "Insight": str(top_product[product_name_col]),
        "Recommendation": "Monitor stock availability and avoid stockouts of this product."
    },

    {
        "Area": "Product Performance",
        "Insight": str(lowest_product[product_name_col]),
        "Recommendation": "Review demand before placing large replenishment orders."
    },

    {
        "Area": "Monthly Sales",
        "Insight": "Monthly sales show changes in business performance.",
        "Recommendation": "Compare monthly sales to identify high and low demand periods."
    },

    {
        "Area": "Future Demand",
        "Insight": f"Forecasted 30-day sales: GBP {forecast_total:,.2f}.",
        "Recommendation": "Use forecast results as a planning estimate and update them when new sales data becomes available."
    },

    {
        "Area": "Sales Monitoring",
        "Insight": f"Average historical daily sales: GBP {average_daily_sales:,.2f}.",
        "Recommendation": "Monitor actual daily sales against forecast values."
    }
]


# -----------------------------------------------------
# 8. DISPLAY RESULTS
# -----------------------------------------------------

print("\n1. OVERALL SALES PERFORMANCE")
print("-" * 50)

print(f"Total Historical Sales : GBP {total_sales:,.2f}")
print(f"Average Daily Sales    : GBP {average_daily_sales:,.2f}")

print(f"Highest Sales Date     : {best_day['Date'].date()}")
print(f"Highest Daily Sales    : GBP {best_day['Total_Sales']:,.2f}")

print(f"Lowest Sales Date      : {lowest_day['Date'].date()}")
print(f"Lowest Daily Sales     : GBP {lowest_day['Total_Sales']:,.2f}")


print("\n2. PRODUCT PERFORMANCE")
print("-" * 50)

print(f"Top Product            : {top_product[product_name_col]}")
print(f"Top Product Sales      : GBP {top_product[product_sales_col]:,.2f}")

print(f"Lowest Product in Top-10 Report: {lowest_product[product_name_col]}")


print("\n3. MONTHLY SALES PERFORMANCE")
print("-" * 50)

print(f"Best Month             : {best_month.iloc[0]}")
print(f"Best Month Sales       : GBP {best_month[monthly_sales_col]:,.2f}")

print(f"Lowest Month           : {lowest_month.iloc[0]}")
print(f"Lowest Month Sales     : GBP {lowest_month[monthly_sales_col]:,.2f}")


print("\n4. NEXT 30 DAYS FORECAST")
print("-" * 50)

print(f"Forecast Total         : GBP {forecast_total:,.2f}")
print(f"Average Daily Forecast : GBP {forecast_average:,.2f}")

print(f"Highest Forecast Date  : {highest_forecast_day['Date'].date()}")
print(f"Highest Forecast Sales : GBP {highest_forecast_day[forecast_sales_col]:,.2f}")

print(f"Lowest Forecast Date   : {lowest_forecast_day['Date'].date()}")
print(f"Lowest Forecast Sales  : GBP {lowest_forecast_day[forecast_sales_col]:,.2f}")


print("\n5. BUSINESS RECOMMENDATIONS")
print("-" * 50)

for item in recommendations:
    print(f"\n{item['Area']}")
    print(f"Insight        : {item['Insight']}")
    print(f"Recommendation: {item['Recommendation']}")


# -----------------------------------------------------
# 9. SAVE BUSINESS RECOMMENDATIONS
# -----------------------------------------------------

insights_df = pd.DataFrame(recommendations)

insights_df.to_csv(
    REPORT_DIR / "business_recommendations.csv",
    index=False
)


# -----------------------------------------------------
# 10. SAVE BUSINESS SUMMARY
# -----------------------------------------------------

summary = pd.DataFrame([
    {
        "Metric": "Historical Total Sales",
        "Value": round(total_sales, 2)
    },
    {
        "Metric": "Average Daily Sales",
        "Value": round(average_daily_sales, 2)
    },
    {
        "Metric": "30-Day Forecast Total",
        "Value": round(forecast_total, 2)
    },
    {
        "Metric": "Average Daily Forecast",
        "Value": round(forecast_average, 2)
    },
    {
        "Metric": "Best Selling Product",
        "Value": str(top_product[product_name_col])
    },
    {
        "Metric": "Best Sales Month",
        "Value": str(best_month.iloc[0])
    }
])

summary.to_csv(
    REPORT_DIR / "business_summary.csv",
    index=False
)


# -----------------------------------------------------
# 11. FINAL STATUS
# -----------------------------------------------------

print("\n" + "=" * 65)
print("BUSINESS INSIGHTS GENERATED SUCCESSFULLY!")
print("=" * 65)

print("\nGenerated Reports:")
print("1. business_recommendations.csv")
print("2. business_summary.csv")

print("\nLocation: outputs/reports/")
print("\nSMARTRETAIL AI - BUSINESS ANALYSIS COMPLETED!")
print("=" * 65)
