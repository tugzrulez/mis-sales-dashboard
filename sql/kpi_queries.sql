-- MIS KPI queries (SQL) for the sales dashboard
-- Table: sales(order_id, order_date, region, category, channel, quantity, unit_price, revenue)

-- 1. Revenue and orders by region
SELECT region,
       COUNT(order_id)        AS orders,
       SUM(quantity)          AS units_sold,
       SUM(revenue)           AS total_revenue,
       AVG(revenue)           AS avg_order_value
FROM sales
GROUP BY region
ORDER BY total_revenue DESC;

-- 2. Monthly revenue trend
SELECT DATE_TRUNC('month', order_date) AS month,
       COUNT(order_id) AS orders,
       SUM(revenue)    AS total_revenue
FROM sales
GROUP BY month
ORDER BY month;

-- 3. Top category per region (window function)
SELECT region, category, total_revenue
FROM (
  SELECT region, category, SUM(revenue) AS total_revenue,
         ROW_NUMBER() OVER (PARTITION BY region ORDER BY SUM(revenue) DESC) AS rn
  FROM sales
  GROUP BY region, category
) ranked
WHERE rn = 1;

-- 4. Data quality check: duplicates and missing values
SELECT COUNT(*) - COUNT(DISTINCT order_id) AS duplicate_orders,
       SUM(CASE WHEN quantity IS NULL THEN 1 ELSE 0 END) AS missing_quantity
FROM sales;
