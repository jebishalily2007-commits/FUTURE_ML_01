
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "Online Retail.xlsx"
OUTPUT_DIR = BASE_DIR / "outputs" / "reports"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 55)
print("       SMARTRETAIL AI - DATA CLEANING")
print("=" * 55)


df = pd.read_excel(DATA_FILE, engine="openpyxl")

original_count = len(df)
print("\nOriginal records:", original_count)


df = df.drop_duplicates()
print("After removing duplicates:", len(df))

df["InvoiceNo"] = df["InvoiceNo"].astype(str)
df = df[~df["InvoiceNo"].str.startswith("C", na=False)]
print("After removing cancellations:", len(df))


df["InvoiceDate"] = pd.to_datetime(
    df["InvoiceDate"], errors="coerce"
)

df = df.dropna(subset=["InvoiceDate"])
df = df[
    (df["Quantity"] > 0) &
    (df["UnitPrice"] > 0)
].copy()
df["Revenue"] = df["Quantity"] * df["UnitPrice"]
cleaned_file = OUTPUT_DIR / "cleaned_retail.csv"
df.to_csv(cleaned_file, index=False)
df["Date"] = df["InvoiceDate"].dt.normalize()

daily_sales = (
    df.groupby("Date")
    .agg(
        Total_Sales=("Revenue", "sum"),
        Total_Quantity=("Quantity", "sum"),
        Total_Invoices=("InvoiceNo", "nunique")
    )
    .reset_index()
)

all_dates = pd.date_range(
    daily_sales["Date"].min(),
    daily_sales["Date"].max(),
    freq="D"
)

daily_sales = (
    daily_sales.set_index("Date")
    .reindex(all_dates, fill_value=0)
    .rename_axis("Date")
    .reset_index()
)

daily_file = OUTPUT_DIR / "daily_sales.csv"
daily_sales.to_csv(daily_file, index=False)

print("\n--- CLEANING SUMMARY ---")
print("Original records:", original_count)
print("Cleaned records:", len(df))
print("Removed records:", original_count - len(df))
print("Daily sales records:", len(daily_sales))
print("Total cleaned revenue: £",
      round(df["Revenue"].sum(), 2))

print("\n[SUCCESS] Data cleaning completed!")
print("Cleaned data:", cleaned_file)
print("Daily sales:", daily_file)

print("=" * 55)
