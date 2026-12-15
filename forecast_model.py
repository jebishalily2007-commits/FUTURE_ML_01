
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# =====================================================
# SMARTRETAIL AI
# SALES FORECASTING & ERROR ANALYSIS SYSTEM
# =====================================================

BASE_DIR = Path(__file__).resolve().parent
REPORT_DIR = BASE_DIR / "outputs" / "reports"
CHART_DIR = BASE_DIR / "outputs" / "charts"

DATA_FILE = REPORT_DIR / "daily_sales.csv"

REPORT_DIR.mkdir(parents=True, exist_ok=True)
CHART_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 65)
print(" SMARTRETAIL AI - FORECASTING & MODEL COMPARISON")
print("=" * 65)

# 1. LOAD DATA
if not DATA_FILE.exists():
    raise FileNotFoundError(
        "daily_sales.csv not found. Run data_cleaning.py first."
    )

df = pd.read_csv(DATA_FILE)

if "Date" not in df.columns:
    raise ValueError("Date column is missing.")

if "Total_Sales" in df.columns:
    df = df.rename(columns={"Total_Sales": "Sales"})
elif "Sales" not in df.columns:
    raise ValueError(
        f"Sales column not found: {df.columns.tolist()}"
    )

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df["Sales"] = pd.to_numeric(df["Sales"], errors="coerce")

df = df.dropna(subset=["Date", "Sales"])
df = df.sort_values("Date").reset_index(drop=True)
df = df.groupby("Date", as_index=False)["Sales"].sum()

if len(df) < 30:
    raise ValueError("At least 30 daily records are required.")

print("\nDATASET INFORMATION")
print("-" * 45)
print("Records:", len(df))
print("Date range:", df["Date"].min(), "to", df["Date"].max())
print(f"Total sales: £{df['Sales'].sum():,.2f}")

# 2. FEATURE ENGINEERING
df["Day"] = df["Date"].dt.day
df["Month"] = df["Date"].dt.month
df["DayOfWeek"] = df["Date"].dt.day_of_week
df["IsWeekend"] = (df["DayOfWeek"] >= 5).astype(int)
df["DayOfYear"] = df["Date"].dt.day_of_year

df["Lag_1"] = df["Sales"].shift(1)
df["Lag_7"] = df["Sales"].shift(7)
df["Rolling_7"] = df["Sales"].shift(1).rolling(7).mean()

df = df.dropna().reset_index(drop=True)

features = [
    "Day", "Month", "DayOfWeek", "IsWeekend",
    "DayOfYear", "Lag_1", "Lag_7", "Rolling_7"
]

X = df[features].to_numpy(dtype=float)
y = df["Sales"].to_numpy(dtype=float)

# 3. CHRONOLOGICAL TRAIN-TEST SPLIT
split_index = int(len(df) * 0.80)

X_train = X[:split_index]
X_test = X[split_index:]

y_train = y[:split_index]
y_test = y[split_index:]

dates_test = df["Date"].iloc[split_index:].reset_index(drop=True)

# 4. STANDARDIZATION
mean = X_train.mean(axis=0)
std = X_train.std(axis=0)
std[std == 0] = 1

X_train_scaled = (X_train - mean) / std
X_test_scaled = (X_test - mean) / std

# 5. LINEAR REGRESSION MODEL
X_train_final = np.column_stack([
    np.ones(len(X_train_scaled)),
    X_train_scaled
])

X_test_final = np.column_stack([
    np.ones(len(X_test_scaled)),
    X_test_scaled
])

coefficients, _, _, _ = np.linalg.lstsq(
    X_train_final,
    y_train,
    rcond=None
)

linear_predictions = np.maximum(
    X_test_final @ coefficients, 0
)

# 6. SEASONAL NAIVE BASELINE
# Predict sales using the same weekday from 7 days earlier.
baseline_predictions = df["Lag_7"].iloc[split_index:].to_numpy()

# 7. EVALUATION FUNCTION
def evaluate_model(actual, predicted):
    errors = actual - predicted

    mae = np.mean(np.abs(errors))
    rmse = np.sqrt(np.mean(errors ** 2))

    nonzero = actual != 0

    if np.any(nonzero):
        mape = np.mean(
            np.abs(errors[nonzero] / actual[nonzero])
        ) * 100
    else:
        mape = 0.0

    return mae, rmse, mape, errors


# 8. COMPARE MODELS
linear_mae, linear_rmse, linear_mape, linear_errors = (
    evaluate_model(y_test, linear_predictions)
)

base_mae, base_rmse, base_mape, base_errors = (
    evaluate_model(y_test, baseline_predictions)
)

comparison_metrics = pd.DataFrame({
    "Model": ["Linear Regression", "Seasonal Naive Baseline"],
    "MAE": [linear_mae, base_mae],
    "RMSE": [linear_rmse, base_rmse],
    "MAPE_Percent": [linear_mape, base_mape]
})

comparison_metrics.to_csv(
    REPORT_DIR / "model_metrics_comparison.csv",
    index=False
)

print("\nMODEL PERFORMANCE COMPARISON")
print("-" * 65)
print(comparison_metrics.to_string(index=False))

# 9. SELECT MODEL BASED ON MAE
if linear_mae <= base_mae:
    best_model = "Linear Regression"
    selected_predictions = linear_predictions
    selected_errors = linear_errors
else:
    best_model = "Seasonal Naive Baseline"
    selected_predictions = baseline_predictions
    selected_errors = base_errors

print("\nBEST MODEL BASED ON TEST MAE")
print("-" * 45)
print(best_model)

# 10. SAVE ACTUAL VS PREDICTED REPORT
prediction_report = pd.DataFrame({
    "Date": dates_test,
    "Actual_Sales": y_test,
    "Linear_Regression": linear_predictions,
    "Seasonal_Naive": baseline_predictions,
    "Selected_Model_Prediction": selected_predictions,
    "Absolute_Error": np.abs(selected_errors)
})

prediction_report.to_csv(
    REPORT_DIR / "model_comparison.csv",
    index=False
)

# 11. ERROR ANALYSIS
error_report = prediction_report.copy()

error_report["Percentage_Error"] = np.where(
    error_report["Actual_Sales"] != 0,
    error_report["Absolute_Error"]
    / error_report["Actual_Sales"] * 100,
    np.nan
)

error_report["Error_Category"] = pd.cut(
    error_report["Percentage_Error"],
    bins=[-np.inf, 10, 20, 30, np.inf],
    labels=["Low", "Moderate", "High", "Very High"]
)

error_report.to_csv(
    REPORT_DIR / "error_analysis.csv",
    index=False
)

print("\nERROR ANALYSIS")
print("-" * 45)
print("Average absolute error: £{:,.2f}".format(
    error_report["Absolute_Error"].mean()
))
print("Highest absolute error: £{:,.2f}".format(
    error_report["Absolute_Error"].max()
))

print("\nError category distribution:")
print(
    error_report["Error_Category"]
    .value_counts(sort=False)
    .to_string()
)

# 12. MODEL COMPARISON CHART
plt.figure(figsize=(10, 5))

plt.bar(
    comparison_metrics["Model"],
    comparison_metrics["MAE"]
)

plt.title("Model Comparison - Mean Absolute Error")
plt.xlabel("Model")
plt.ylabel("MAE (£)")
plt.tight_layout()

plt.savefig(
    CHART_DIR / "model_comparison.png",
    dpi=300
)
plt.close()

# 13. ACTUAL VS PREDICTED CHART
plt.figure(figsize=(12, 5))

plt.plot(
    dates_test,
    y_test,
    label="Actual Sales"
)

plt.plot(
    dates_test,
    linear_predictions,
    label="Linear Regression"
)

plt.plot(
    dates_test,
    baseline_predictions,
    label="Seasonal Naive Baseline"
)

plt.title("Actual vs Predicted Sales")
plt.xlabel("Date")
plt.ylabel("Sales (£)")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    CHART_DIR / "actual_vs_predicted.png",
    dpi=300
)
plt.close()

# 14. ERROR DISTRIBUTION CHART
plt.figure(figsize=(10, 5))

plt.hist(
    selected_errors,
    bins=20,
    edgecolor="black"
)

plt.title("Forecast Error Distribution")
plt.xlabel("Forecast Error (£)")
plt.ylabel("Number of Days")
plt.tight_layout()

plt.savefig(
    CHART_DIR / "error_distribution.png",
    dpi=300
)
plt.close()

# 15. NEXT 30 DAYS FORECAST
# Use Linear Regression recursively for a consistent
# future forecast from the trained regression model.

history = pd.read_csv(DATA_FILE)

history["Date"] = pd.to_datetime(
    history["Date"], errors="coerce"
)

sales_col = (
    "Total_Sales"
    if "Total_Sales" in history.columns
    else "Sales"
)

history["Sales"] = pd.to_numeric(
    history[sales_col], errors="coerce"
)

history = history.dropna(subset=["Date", "Sales"])
history = history.sort_values("Date").reset_index(drop=True)
history = history.groupby("Date", as_index=False)["Sales"].sum()

forecast_results = []

for _ in range(30):

    next_date = (
        history["Date"].iloc[-1] + pd.Timedelta(days=1)
    )

    weekday = next_date.day_of_week

    row = np.array([[
        next_date.day,
        next_date.month,
        weekday,
        int(weekday >= 5),
        next_date.day_of_year,
        float(history["Sales"].iloc[-1]),
        float(history["Sales"].iloc[-7]),
        float(history["Sales"].tail(7).mean())
    ]], dtype=float)

    row_scaled = (row - mean) / std

    row_final = np.column_stack([
        np.ones(1), row_scaled
    ])

    prediction = row_final @ coefficients

    predicted_sales = max(
        0.0,
        float(np.asarray(prediction).reshape(-1)[0])
    )

    forecast_results.append({
        "Date": next_date,
        "Forecasted_Sales": predicted_sales
    })

    history = pd.concat([
        history,
        pd.DataFrame({
            "Date": [next_date],
            "Sales": [predicted_sales]
        })
    ], ignore_index=True)

forecast_df = pd.DataFrame(forecast_results)

forecast_df.to_csv(
    REPORT_DIR / "next_30_days_forecast.csv",
    index=False
)

# 16. FORECAST CHART
plt.figure(figsize=(12, 5))

plt.plot(
    forecast_df["Date"],
    forecast_df["Forecasted_Sales"],
    marker="o",
    label="30-Day Forecast"
)

plt.title("SmartRetail AI - Next 30 Days Sales Forecast")
plt.xlabel("Date")
plt.ylabel("Forecasted Sales (£)")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig(
    CHART_DIR / "next_30_days_forecast.png",
    dpi=300
)
plt.close()

# 17. FINAL SUMMARY
print("\n30-DAY SALES FORECAST")
print("-" * 45)
print(forecast_df.head(10).to_string(index=False))

print("\nTotal forecasted sales: £{:,.2f}".format(
    forecast_df["Forecasted_Sales"].sum()
))

print("\nGENERATED REPORTS")
print("-" * 45)

for filename in [
    "model_metrics_comparison.csv",
    "model_comparison.csv",
    "error_analysis.csv",
    "next_30_days_forecast.csv"
]:
    print(" -", filename)

print("\nGENERATED CHARTS")
print("-" * 45)

for filename in [
    "model_comparison.png",
    "actual_vs_predicted.png",
    "error_distribution.png",
    "next_30_days_forecast.png"
]:
    print(" -", filename)

print("\nSUCCESS: SMARTRETAIL AI ANALYSIS COMPLETED!")
print("=" * 65)
