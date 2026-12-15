
from pathlib import Path
import pandas as pd

print("=" * 60)
print("       SMARTRETAIL AI - DATA ANALYSIS")
print("=" * 60)

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "Online Retail.xlsx"
if not DATA_FILE.exists():

    print("\n[ERROR] Dataset not found!")
    print("Expected location:", DATA_FILE)

else:

    print("\n[INFO] Loading retail dataset...")

    df = pd.read_excel(DATA_FILE, engine="openpyxl")

    print("[SUCCESS] Dataset loaded successfully!")
    print("\n--- DATASET OVERVIEW ---")
    print("Total Records:", df.shape[0])
    print("Total Columns:", df.shape[1])

    print("\n--- FIRST 5 RECORDS ---")
    print(df.head())

    print("\n--- COLUMN NAMES ---")
    print(df.columns.tolist())
    print("\n--- MISSING VALUES ---")
    print(df.isnull().sum())
    print("\n--- DUPLICATE RECORDS ---")
    print("Duplicates:", df.duplicated().sum())
    print("\n--- SALES OVERVIEW ---")

    df["Revenue"] = df["Quantity"] * df["UnitPrice"]

    print("Total Revenue: £", round(df["Revenue"].sum(), 2))
    print("Total Transactions:", df["InvoiceNo"].nunique())
    print("Total Products:", df["StockCode"].nunique())

    print("\n" + "=" * 60)
    print("       INITIAL DATA ANALYSIS COMPLETED")
    print("=" * 60)
