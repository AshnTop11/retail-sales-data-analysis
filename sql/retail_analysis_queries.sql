-- ============================================================================
-- Retail Sales Exploratory Analysis Queries (PostgreSQL / SQLite compatible)
-- Table: retail_sales_cleaned
-- ============================================================================

-- 1. Overall Business KPIs
SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(quantity) AS total_units_sold,
    ROUND(SUM(total_sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(SUM(profit) * 100.0 / NULLIF(SUM(total_sales), 0), 2) AS profit_margin_pct,
    ROUND(SUM(total_sales) * 1.0 / COUNT(DISTINCT order_id), 2) AS avg_order_value
FROM retail_sales_cleaned;


-- 2. Monthly Revenue & Profit Trend
SELECT
    SUBSTR(order_date, 1, 7) AS order_month,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(SUM(total_sales), 2) AS monthly_revenue,
    ROUND(SUM(profit), 2) AS monthly_profit,
    ROUND(SUM(profit) * 100.0 / NULLIF(SUM(total_sales), 0), 2) AS margin_pct
FROM retail_sales_cleaned
GROUP BY SUBSTR(order_date, 1, 7)
ORDER BY order_month;


-- 3. Performance by Product Category
SELECT
    category,
    COUNT(DISTINCT order_id) AS orders,
    SUM(quantity) AS units_sold,
    ROUND(SUM(total_sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(SUM(profit) * 100.0 / NULLIF(SUM(total_sales), 0), 2) AS margin_pct
FROM retail_sales_cleaned
GROUP BY category
ORDER BY revenue DESC;


-- 4. Regional Performance Breakdown
SELECT
    region,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(SUM(total_sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(SUM(profit) * 100.0 / NULLIF(SUM(total_sales), 0), 2) AS margin_pct
FROM retail_sales_cleaned
GROUP BY region
ORDER BY revenue DESC;


-- 5. Top 5 Best-Selling Products by Revenue
SELECT
    product_name,
    category,
    SUM(quantity) AS total_units,
    ROUND(SUM(total_sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit
FROM retail_sales_cleaned
GROUP BY product_name, category
ORDER BY total_revenue DESC
LIMIT 5;


-- 6. Sales Channel Performance
SELECT
    sales_channel,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(SUM(total_sales), 2) AS revenue,
    ROUND(AVG(total_sales), 2) AS avg_order_value,
    ROUND(SUM(profit), 2) AS profit
FROM retail_sales_cleaned
GROUP BY sales_channel
ORDER BY revenue DESC;


-- 7. Impact of Discount Tiers on Profit Margin
SELECT
    CASE
        WHEN discount = 0 THEN '0% (No Discount)'
        WHEN discount <= 0.10 THEN '5% - 10%'
        ELSE '15% - 25%'
    END AS discount_tier,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(SUM(total_sales), 2) AS revenue,
    ROUND(SUM(profit), 2) AS profit,
    ROUND(SUM(profit) * 100.0 / NULLIF(SUM(total_sales), 0), 2) AS margin_pct
FROM retail_sales_cleaned
GROUP BY discount_tier
ORDER BY margin_pct DESC;
