# MIS Sales Dashboard — Data Cleaning, KPI Reporting & SQL

An end-to-end MIS reporting project by **Tugral Azmi**: taking raw, dirty sales
data and turning it into clean KPI reports a manager can act on.

## What this project shows
- **Data cleaning** — deduplication, text standardisation, missing-value handling
- **KPI reporting** — revenue, orders, units and average order value by region,
  category, channel and month
- **SQL** — aggregation, monthly trends, window functions, data-quality checks
- **Excel / Power Query workflow** — the same steps documented for Excel users

## Structure
```
data/sales_raw.csv        Raw data with duplicates, missing values, messy text
data/sales_clean.csv      Cleaned output
clean_and_report.py       Cleaning + KPI pipeline (Python/pandas)
sql/kpi_queries.sql       Equivalent KPI queries in SQL
reports/kpi_by_*.csv      Generated KPI summaries
docs/power-query-steps.md How to do the same cleaning in Excel Power Query
```

## Run it
```bash
pip install pandas
python clean_and_report.py
```

## Key results (sample data)
- 2,025 raw rows → 2,000 clean orders after deduplication
- KPI tables generated for region, category, channel and monthly trend

## Skills demonstrated
MIS Reporting · Data Cleaning · Data Validation · Microsoft Excel ·
Power Query · SQL · KPI Dashboards · Python (pandas)

*Sample dataset created for demonstration; no real company data.*
