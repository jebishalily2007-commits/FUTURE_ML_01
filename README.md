# 📊 SmartRetail AI – Sales Forecasting & Inventory Intelligence System

## 🚀 Project Overview

SmartRetail AI is a machine learning-based retail analytics and sales forecasting project designed to analyse historical sales data, identify business trends, compare forecasting models, and generate future sales predictions.

The system transforms raw retail transaction data into meaningful business insights through data analysis, visualization, forecasting, and an interactive dashboard.

## 🎯 Project Objectives

- Analyse historical retail sales data.
- Clean and preprocess transaction records.
- Identify top-selling products and countries.
- Analyse daily and monthly sales trends.
- Develop and evaluate sales forecasting models.
- Generate a 30-day sales forecast.
- Provide business recommendations for inventory planning.
- Present insights through an interactive dashboard.

## 📂 Dataset Information

**Dataset:** UCI Online Retail Dataset

**Source:** UCI Machine Learning Repository

**Dataset period:** December 2010 – December 2011

**Original records:** 541,909

**Original columns:** 8

The dataset contains retail transactions, including invoice numbers, product descriptions, quantities, prices, invoice dates, customer IDs, and countries.

**Note:** This is historical UK retail data. The forecast is a demonstration based on the available historical period and is not a live market prediction.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Streamlit
- Visual Studio Code

## ⚙️ Project Workflow

### 1. Data Analysis
- Dataset overview
- Missing value identification
- Duplicate record detection
- Revenue analysis

### 2. Data Cleaning
- Duplicate removal
- Cancelled transaction removal
- Invalid quantity and price filtering
- Date conversion
- Revenue calculation
- Daily sales aggregation

### 3. Sales Analysis
- Daily sales trends
- Monthly sales performance
- Top 10 products
- Country-wise sales analysis

### 4. Sales Forecasting
- Time-based feature engineering
- Lag and rolling features
- Chronological training and testing split
- Linear Regression
- Seasonal Naive Baseline
- Model performance comparison
- 30-day future sales prediction

### 5. Business Insights
- Sales performance analysis
- Product performance insights
- Monthly demand observations
- Inventory planning recommendations

### 6. Interactive Dashboard
Developed using Streamlit with:
- Business KPI cards
- Daily sales trend chart
- Monthly sales chart
- Top product analysis
- Country-wise sales visualization
- 30-day forecast chart
- Business recommendations
- Forecast data table

## 📈 Model Evaluation Results

| Evaluation Metric | Linear Regression | Seasonal Naive |
|---|---:|---:|
| MAE | £16,144.34 | £14,681.06 |
| RMSE | £24,919.62 | £25,208.91 |
| MAPE | 28.66% | 34.09% |

**Model observation:** Seasonal Naive achieved the lowest MAE, while Linear Regression achieved lower RMSE and MAPE.

The 30-day forecast was generated using the recursive Linear Regression model.

## 💡 Key Business Insights

- Historical cleaned sales: £10,642,110.80
- Average daily sales: £28,454.84
- Highest sales month: November 2011
- Top product in the top-product report: DOTCOM POSTAGE
- 30-day forecast total: £1,220,503.44

These insights can support historical sales monitoring and inventory planning.

## 📁 Project Structure

```text
FUTURE_ML_01/
│
├── data/
│   └── Online Retail.xlsx
│
├── outputs/
│   ├── charts/
│   └── reports/
│
├── smartretail.py
├── data_analysis.py
├── data_cleaning.py
├── sales_analysis.py
├── forecast_model.py
├── business_insights.py
├── dashboard.py
└── README.md
```

## ▶️ How to Run the Project

### Step 1: Install dependencies

```bash
py -m pip install pandas numpy matplotlib seaborn openpyxl streamlit
```

### Step 2: Run data analysis

```bash
py data_analysis.py
```

### Step 3: Run data cleaning

```bash
py data_cleaning.py
```

### Step 4: Run sales analysis

```bash
py sales_analysis.py
```

### Step 5: Run forecasting

```bash
py forecast_model.py
```

### Step 6: Generate business insights

```bash
py business_insights.py
```

### Step 7: Launch interactive dashboard

```bash
py -m streamlit run dashboard.py
```

The dashboard will open in your web browser.

## 🌟 Project Outcome

SmartRetail AI demonstrates how historical retail transaction data can be transformed into useful business intelligence through data preprocessing, forecasting, model evaluation, visualization, and interactive reporting.

## 👩‍💻 Developed By

**Jebisha Lily D**

B.Tech – Artificial Intelligence and Data Science

Anna University Regional Campus, Tirunelveli

**Internship:** Future Interns – Machine Learning

---

*Built with Python | Data Analytics | Machine Learning | Streamlit*
