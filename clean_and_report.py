"""MIS Sales Dashboard - data cleaning + KPI reporting pipeline.

Reads raw (dirty) sales data, cleans it the way an MIS executive would
(deduplication, standardising text, handling missing values), then builds
KPI summaries by region, category, channel and month.
"""
import pandas as pd

raw = pd.read_csv("data/sales_raw.csv")
print(f"Raw rows: {len(raw)}")

df = raw.copy()
df = df.drop_duplicates(subset="order_id")                 # remove duplicate orders
df["region"] = df["region"].str.strip().str.title()        # standardise region names
df["order_date"] = pd.to_datetime(df["order_date"])
df["quantity"] = df["quantity"].fillna(df["quantity"].median())  # fill missing qty
df["revenue"] = df["quantity"] * df["unit_price"]
print(f"Clean rows: {len(df)}")

df.to_csv("data/sales_clean.csv", index=False)

def kpi(group):
    return df.groupby(group).agg(
        orders=("order_id", "count"),
        units=("quantity", "sum"),
        revenue=("revenue", "sum"),
        avg_order_value=("revenue", "mean"),
    ).round(2).sort_values("revenue", ascending=False)

for name, col in [("region", "region"), ("category", "category"), ("channel", "channel")]:
    out = kpi(col)
    out.to_csv(f"reports/kpi_by_{name}.csv")
    print(f"\nKPI by {name}\n{out}")

df["month"] = df["order_date"].dt.to_period("M").astype(str)
monthly = kpi("month").sort_index()
monthly.to_csv("reports/kpi_by_month.csv")
print(f"\nMonthly trend\n{monthly}")
print(f"\nTotal revenue: {df['revenue'].sum():,.2f} | Orders: {len(df)} | AOV: {df['revenue'].mean():,.2f}")
