# E-Commerce Revenue Analytics

End-to-end analytics portfolio project using the **Olist Brazilian E-Commerce** dataset.

## Problem Statement

Analyze marketplace order, customer, product, payment, and review data to uncover revenue trends, customer behavior, product performance, and actionable business recommendations.

## Tools

- **Python** (pandas) — data cleaning
- **PostgreSQL** — relational schema and SQL analysis
- **Power BI / Tableau** — interactive dashboard
- **GitHub** — portfolio hosting

## Project Structure

```
├── data/
│   ├── raw/              # Original Olist CSVs (untouched)
│   └── cleaned/          # Cleaned CSVs ready for SQL load
├── sql/
│   ├── schema.sql        # PostgreSQL table definitions
│   ├── load_notes.md     # Database setup instructions
│   └── queries/          # KPI analysis queries
├── notebooks/
│   └── data_cleaning.ipynb
├── scripts/
│   ├── clean_data.py
│   └── load_to_postgres.py
├── dashboard/            # Power BI / Tableau files
├── README.md
└── insights_report.md
```

## Quick Start

### 1. Install dependencies

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### 2. Clean the data

```powershell
python scripts/clean_data.py
```

### 3. Load into PostgreSQL

Create database, set `.env`:

```
DATABASE_URL=postgresql://USER:PASS@localhost:5432/ecommerce
```

Then:

```powershell
python scripts/load_to_postgres.py
```

### 4. Run SQL queries

Open files in `sql/queries/` in pgAdmin or DBeaver.

### 5. Build dashboard

Connect Power BI to PostgreSQL and build pages:
- Executive Overview
- Customer Insights
- Product Performance
- Sales Trends

## Key Olist Notes

| Topic | Detail |
|---|---|
| Customer ID | `customer_id` is per-order; use `customer_unique_id` for retention/CLV |
| Profit | No product cost column — use revenue, freight, payments |
| Revenue filter | Use `order_status = 'delivered'` for GMV |
| Categories | Portuguese names + English translation table |

## KPIs Covered

- Monthly GMV and product revenue
- Average Order Value (AOV)
- Repeat customer rate
- Customer Lifetime Value (CLV)
- Product category performance
- RFM segmentation
- Cohort analysis
- Geographic and day-of-week trends

## Key Findings

Based on analysis of 99,441 delivered orders ($15.4M GMV):

- **Revenue concentrated in a few categories and in SP / RJ / MG**: Top 3 categories (health_beauty, watches_gifts, bed_bath_table) account for 26% of product revenue. Top 3 states (SP, RJ, MG) represent 62.5% of GMV, with São Paulo alone at 37.4%.

- **Very low repeat rate → acquisition-heavy marketplace**: Only 3.0% of customers made more than one delivered order (2,801 repeat customers out of 93,358 total). This is a marketplace of one-off purchases, not a loyalty-driven business.

- **Freight is material in GMV; some categories are shipping-heavy**: Freight represents 14.26% of total GMV, with higher rates in heavy/bulky categories like furniture_decor (19.1%) and construction_tools_construction (19.5%).

- **Incomplete months at the start and end of the extract — do not call them crashes**: Data shows incomplete months at start (Sept 2016) and end (partial Aug 2018). Use full years 2017 and Jan–Aug 2018 for trend analysis.

- **Late deliveries correlate with worse review scores**: Orders delivered late have average review score of 2.57 vs 4.29 for on-time orders. 5-star reviews are associated with deliveries 12.7 days early on average, while 1-star reviews correlate with deliveries 3.4 days late.

## Dashboard

See `dashboard/DASHBOARD_GUIDE.md` for detailed Power BI/Tableau setup instructions. Key metrics to visualize:

- Total GMV: $15.4M
- Total Orders: 99,441
- Repeat Customer Rate: 3.0%
- Average Review Score: 4.0
- Top Category: health_beauty ($1.41M)
- Top State: São Paulo ($5.77M)

## Insights Report

See `insights_report.md` for detailed business recommendations based on the analysis.

## License

Dataset: [Olist Brazilian E-Commerce](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) (Kaggle)
