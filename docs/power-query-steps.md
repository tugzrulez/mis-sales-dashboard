# Same cleaning in Excel Power Query
1. Data > From Text/CSV > load sales_raw.csv
2. Remove Duplicates on order_id (Home > Remove Rows > Remove Duplicates)
3. Transform region: Trim, then Capitalize Each Word
4. Replace missing quantity: select column > Replace Values (null -> median) or Fill Down after sorting
5. Add Column > Custom Column: revenue = quantity * unit_price
6. Close & Load, then Insert > PivotTable for KPI by region/category/month
7. Add slicers for region and channel to make it a dashboard
