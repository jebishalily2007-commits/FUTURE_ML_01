
"""
============================================================
 PROJECT      : SMARTRETAIL AI
 DESCRIPTION  : Festival-Aware Sales Forecasting &
                Inventory Intelligence System
 INTERNSHIP   : Future Interns
 TASK         : Task 1 - Sales & Demand Forecasting
 LANGUAGE     : Python
============================================================

Purpose:
    Analyze historical retail sales, identify patterns,
    forecast future demand, and generate business insights.
"""

from pathlib import Path
from datetime import datetime
import sys

PROJECT_NAME = "SMARTRETAIL AI"
PROJECT_VERSION = "1.0.0"

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"
REPORT_DIR = OUTPUT_DIR / "reports"
CHART_DIR = OUTPUT_DIR / "charts"
def create_project_structure():
    """Create the required folders automatically."""

    folders = [
        DATA_DIR,
        OUTPUT_DIR,
        REPORT_DIR,
        CHART_DIR
    ]

    for folder in folders:
        folder.mkdir(parents=True, exist_ok=True)

    print("[SUCCESS] Project folders are ready")

def display_project_info():

    print("\n" + "=" * 62)
    print("                 SMARTRETAIL AI")
    print("       INTELLIGENT RETAIL FORECASTING SYSTEM")
    print("=" * 62)

    print(f" Project Version : {PROJECT_VERSION}")
    print(" Internship      : Future Interns")
    print(" Task            : Sales & Demand Forecasting")
    print(" Technology      : Python & Machine Learning")
    print(" Special Feature : Festival-Aware Demand Analysis")

    print("-" * 62)
    print(" SYSTEM INITIALIZATION")
    print("-" * 62)

    print(f" Date & Time     : {datetime.now():%d-%m-%Y %H:%M:%S}")
    print(f" Python Version  : {sys.version.split()[0]}")
    print(f" Project Path    : {BASE_DIR}")

def check_dataset():

    dataset_path = DATA_DIR / "sales_data.csv"

    if dataset_path.exists():
        print("[SUCCESS] Sales dataset found.")
        return True

    print("[INFO] Sales dataset is not available yet.")
    print("[NEXT] Add sales_data.csv inside the data folder.")
    return False
def main():

    display_project_info()

    print("\n[1/2] Preparing project structure...")
    create_project_structure()

    print("\n[2/2] Checking dataset...")
    dataset_available = check_dataset()

    print("\n" + "=" * 62)

    if dataset_available:
        print(" STATUS : PROJECT SETUP COMPLETED")
    else:
        print(" STATUS : SETUP COMPLETED - DATASET PENDING")

    print("=" * 62)
    print(" Next Stage: Retail Data Analysis & Forecasting")
    print(" Developed for Future Interns ML Internship")
    print("=" * 62)


if __name__ == "__main__":
    main()
