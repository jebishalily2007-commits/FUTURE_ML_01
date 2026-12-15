
from pathlib import Path
import pandas as pd
import streamlit as st

# =====================================================
# SMARTRETAIL AI - INTERACTIVE BUSINESS DASHBOARD
# =====================================================

BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "outputs" / "reports"

st.set_page_config(
    page_title="SmartRetail AI Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------- CUSTOM STYLE ----------------

st.markdown("""
<style>
.main {
    background-color: #f5f7fb;
}
[data-testid="stMetric"] {
    background-color: white;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #e5e7eb;
}
h1 {
    color: #172554;
}
h2, h3 {
    color: #1e3a8a;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HELPER FUNCTIONS ----------------

def load_report(filename, date_column=None):
    path = REPORT_DIR / filename

    if not path.exists():
        st.error(f"Missing report: {filename}")
        st.stop()

    return pd.read_csv(path, parse_dates=[date_column] if date_column else None)


def find_column(df, names):
    for name in names:
        if name in df.columns:
            return name
    return None


def money(value):
    return f"£{value:,.2f}"


# ---------------- LOAD DATA ----------------

daily = load_report("daily_sales.csv", "Date")
monthly = load_report("monthly_sales.csv")
products = load_report("top_products.csv")
countries = load_report("country_sales.csv")
forecast = load_report("next_30_days_forecast.csv", "Date")
recommendations = load_report("business_recommendations.csv")

# Identify report columns
daily_sales_col = find_column(daily, ["Total_Sales", "Sales", "Revenue"])
monthly_sales_col = find_column(monthly, ["Total_Sales", "Revenue", "Sales"])
product_name_col = find_column(products, ["Description", "Product", "ProductName"])
product_sales_col = find_column(products, ["Revenue", "Total_Sales", "Sales"])
country_name_col = find_column(countries, ["Country"])
country_sales_col = find_column(countries, ["Revenue", "Total_Sales", "Sales"])
forecast_sales_col = find_column(
    forecast,
    ["Forecasted_Sales", "Forecast_Sales", "Predicted_Sales", "Forecast"]
)

required = [
    daily_sales_col,
    monthly_sales_col,
    product_name_col,
    product_sales_col,
    country_name_col,
    country_sales_col,
    forecast_sales_col
]

if any(col is None for col in required):
    st.error("A required report column is missing. Please check the CSV files.")
    st.stop()

# ---------------- HEADER ----------------

st.title("📊 SmartRetail AI")
st.subheader("Sales Forecasting & Inventory Intelligence Dashboard")

st.caption(
    "Historical Retail Analytics | Sales Performance | 30-Day Forecast"
)

st.divider()

# ---------------- SIDEBAR FILTER ----------------

st.sidebar.title("Dashboard Controls")

min_date = daily["Date"].min().date()
max_date = daily["Date"].max().date()

selected_dates = st.sidebar.date_input(
    "Select sales date range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:
    start_date, end_date = selected_dates
else:
    start_date, end_date = min_date, max_date

filtered_daily = daily[
    (daily["Date"].dt.date >= start_date) &
    (daily["Date"].dt.date <= end_date)
].copy()

if filtered_daily.empty:
    st.warning("No sales data available for the selected date range.")
    st.stop()

# ---------------- KPI CARDS ----------------

total_sales = filtered_daily[daily_sales_col].sum()
average_sales = filtered_daily[daily_sales_col].mean()
total_quantity = filtered_daily["Total_Quantity"].sum()
total_invoices = filtered_daily["Total_Invoices"].sum()

forecast_total = forecast[forecast_sales_col].sum()

st.markdown("### Business Performance Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Sales", money(total_sales))
c2.metric("Average Daily Sales", money(average_sales))
c3.metric("Quantity Sold", f"{total_quantity:,.0f}")
c4.metric("Total Invoices", f"{total_invoices:,.0f}")

st.divider()

# ---------------- DAILY SALES TREND ----------------

st.markdown("### 📈 Daily Sales Trend")

daily_chart = filtered_daily[["Date", daily_sales_col]].set_index("Date")

st.line_chart(
    daily_chart,
    y=daily_sales_col,
    x_label="Date",
    y_label="Sales (£)",
    use_container_width=True
)

# ---------------- MONTHLY SALES ----------------

st.markdown("### 📅 Monthly Sales Performance")

month_col = find_column(monthly, ["Month", "Date"])

if month_col:
    monthly_chart = monthly[[month_col, monthly_sales_col]].copy()
    monthly_chart[month_col] = monthly_chart[month_col].astype(str)
    monthly_chart = monthly_chart.set_index(month_col)

    st.bar_chart(
        monthly_chart,
        y=monthly_sales_col,
        x_label="Month",
        y_label="Sales (£)",
        use_container_width=True
    )
else:
    st.info("Monthly chart unavailable: month column not found.")

st.divider()

# ---------------- PRODUCT & COUNTRY ANALYSIS ----------------

left, right = st.columns(2)

with left:
    st.markdown("### 🏆 Top 10 Products")

    product_chart = products[
        [product_name_col, product_sales_col]
    ].sort_values(product_sales_col, ascending=False).head(10)

    product_chart = product_chart.set_index(product_name_col)

    st.bar_chart(
        product_chart,
        use_container_width=True
    )

    st.caption(
        "Note: DOTCOM POSTAGE is a postage charge, not a normal retail product."
    )

with right:
    st.markdown("### 🌍 Country-wise Sales")

    country_chart = countries[
        [country_name_col, country_sales_col]
    ].sort_values(country_sales_col, ascending=False).head(10)

    country_chart = country_chart.set_index(country_name_col)

    st.bar_chart(
        country_chart,
        use_container_width=True
    )

st.divider()

# ---------------- FORECAST ----------------

st.markdown("### 🔮 Next 30 Days Sales Forecast")

forecast_chart = forecast[["Date", forecast_sales_col]].copy()
forecast_chart = forecast_chart.set_index("Date")

st.line_chart(
    forecast_chart,
    y=forecast_sales_col,
    x_label="Forecast Date",
    y_label="Predicted Sales (£)",
    use_container_width=True
)

f1, f2 = st.columns(2)

f1.metric("30-Day Forecast Total", money(forecast_total))
f2.metric(
    "Average Forecast per Day",
    money(forecast[forecast_sales_col].mean())
)

st.caption(
    "Forecast is a historical-data-based demonstration using the 2010–2011 "
    "retail dataset. It is not a live 2026 market prediction."
)

st.divider()

# ---------------- BUSINESS RECOMMENDATIONS ----------------

st.markdown("### 💡 Business Recommendations")

for _, row in recommendations.iterrows():
    with st.expander(str(row["Area"])):
        st.write("**Insight:**", row["Insight"])
        st.write("**Recommendation:**", row["Recommendation"])

# ---------------- DATA TABLE ----------------

st.markdown("### 📋 Forecast Data")

st.dataframe(
    forecast,
    use_container_width=True,
    hide_index=True
)

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "SmartRetail AI | Built with Python, Pandas and Streamlit"
)
st.caption(
    "Dataset: UCI Online Retail | Historical period: December 2010 – December 2011"
)
