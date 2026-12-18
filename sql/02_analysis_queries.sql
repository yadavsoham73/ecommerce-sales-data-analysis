-- E-Commerce Sales Data Analysis
-- Run after importing the cleaned data into ecommerce_sales.online_retail.

USE ecommerce_sales;

-- 1. Basic coverage
SELECT
    COUNT(*) AS transaction_lines,
    COUNT(DISTINCT invoice_no) AS invoices,
    COUNT(DISTINCT customer_id) AS customers,
    COUNT(DISTINCT country) AS countries
FROM online_retail;

-- 2. Monthly revenue (gross line value; validate cancellation handling first)
SELECT
    DATE_FORMAT(invoice_date, '%Y-%m') AS sales_month,
    ROUND(SUM(quantity * unit_price), 2) AS gross_revenue_gbp
FROM online_retail
GROUP BY DATE_FORMAT(invoice_date, '%Y-%m')
ORDER BY sales_month;

-- 3. Revenue by country
SELECT
    country,
    ROUND(SUM(quantity * unit_price), 2) AS gross_revenue_gbp
FROM online_retail
GROUP BY country
ORDER BY gross_revenue_gbp DESC;

-- 4. Top products by gross line value
SELECT
    stock_code,
    MAX(description) AS product_name,
    SUM(quantity) AS units_sold,
    ROUND(SUM(quantity * unit_price), 2) AS gross_revenue_gbp
FROM online_retail
GROUP BY stock_code
ORDER BY gross_revenue_gbp DESC
LIMIT 10;

-- 5. Average order value (invoice-level net value)
WITH invoice_totals AS (
    SELECT
        invoice_no,
        SUM(quantity * unit_price) AS invoice_value
    FROM online_retail
    GROUP BY invoice_no
)
SELECT
    ROUND(AVG(invoice_value), 2) AS average_order_value_gbp
FROM invoice_totals;

-- Note: These are starter queries. We will explicitly define treatment of
-- cancellations, returns, missing customer IDs, and invalid prices before
-- publishing final business KPIs.
