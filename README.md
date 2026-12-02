<div align="center">

# 🛍️ E-Commerce Sales & Customer Analytics
### An end-to-end data analytics portfolio project

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://python.org)
[![SQL](https://img.shields.io/badge/SQL-SQLite-003B57?logo=sqlite&logoColor=white)](https://sqlite.org)
[![Pandas](https://img.shields.io/badge/Data-Pandas-150458?logo=pandas)](https://pandas.pydata.org)
[![Status](https://img.shields.io/badge/Project-Portfolio%20Case%20Study-7C3AED)](#)
[![Data](https://img.shields.io/badge/Dataset-Synthetic%20Demo-orange)](#data-disclaimer)

**Turning order-level data into practical commercial insights.**

</div>

---

## 📌 Project overview

This project demonstrates a complete analyst workflow: generating a reproducible sample dataset, cleaning and exploring it with Python, querying business questions with SQL, and exporting charts for a dashboard or presentation.

The data is **synthetic demonstration data**. It is designed to make the workflow runnable immediately; it is not a claim about a real retailer.

## 🎯 Business questions

| Area | Questions explored |
|---|---|
| Revenue | How do sales change month by month? |
| Products | Which categories and products contribute most to sales? |
| Customers | How many repeat customers are there? |
| Orders | What are the average order value and order volume? |
| Delivery | How long do orders take to reach customers? |

## 🧰 Tech stack

**Python:** Pandas, NumPy, Matplotlib  
**SQL:** SQLite, joins, CTEs, CASE, aggregations, window functions  
**Analytics workflow:** data generation, validation, cleaning, EDA, KPI reporting, visualisation

## 🗂️ Repository structure

```text
ecommerce-sales-customer-analytics/
├── data/                 # Generated CSVs (created locally)
├── outputs/              # Charts and KPI summary (created locally)
├── scripts/
│   ├── generate_data.py  # Reproducible sample data generator
│   └── analyze.py        # Cleaning, KPIs and visualisations
├── sql/
│   └── analysis.sql      # Business analysis queries
├── .gitignore
├── requirements.txt
└── README.md
```

## 🚀 Run locally

```bash
# 1. Clone the repository
git clone https://github.com/27sejal/ecommerce-sales-customer-analytics.git
cd ecommerce-sales-customer-analytics

# 2. Create and activate a virtual environment
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Generate the sample data
python scripts/generate_data.py

# 5. Run the analysis
python scripts/analyze.py
```

Charts and a KPI summary are saved in `outputs/`. Generated CSV files are saved in `data/`.

## 📊 Key metrics produced

- Total revenue and number of orders
- Average order value (AOV)
- Monthly revenue trend
- Revenue by product category
- Top products by revenue
- Repeat-customer share
- Average delivery duration

> **Interpretation note:** The generated numbers are examples for demonstrating the analytical method. Re-run the scripts to reproduce them; do not quote them as real-world business findings.

## 🧠 SQL skills demonstrated

The SQL file includes revenue aggregation, category ranking, monthly trends, customer repeat-purchase analysis, delivery performance, and window-function ranking.

## 📈 Visual outputs

After running the analysis, inspect the generated PNG charts in `outputs/`. These can also be imported into a Power BI report.

## 🔍 Data quality checks

The analysis checks duplicate order IDs, missing values, invalid quantities/prices, and delivery dates that occur before purchase dates. The scripts keep the generated source data separate from derived outputs.

## 💼 Business recommendations framework

Use the results to identify categories worth investigating, customer segments that may benefit from retention campaigns, and delivery stages where service improvements could matter. Recommendations should be based on the actual output after running the analysis.

## 🗺️ Next improvements

- Connect the cleaned tables to Power BI and publish an interactive dashboard.
- Add cohort-based retention and RFM customer segmentation.
- Compare promotional and non-promotional periods.
- Add automated tests and a scheduled refresh workflow.

## 📚 Data disclaimer

All records are programmatically generated for learning and portfolio demonstration. No customer personal information or confidential company data is included.

---

<div align="center">

**Built as a practical Data Analyst portfolio case study**  
Python • SQL • Business Analysis • Data Visualisation

</div>
