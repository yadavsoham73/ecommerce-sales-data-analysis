-- Run after importing data into ecommerce_sales.online_retail.
USE ecommerce_sales;

-- 1. Null checks
SELECT
    SUM(invoice_no IS NULL OR invoice_no = '') AS missing_invoice_no,
    SUM(stock_code IS NULL OR stock_code = '') AS missing_stock_code,
    SUM(description IS NULL OR description = '') AS missing_description,
    SUM(invoice_date IS NULL) AS missing_invoice_date,
    SUM(customer_id IS NULL OR customer_id = '') AS missing_customer_id,
    SUM(country IS NULL OR country = '') AS missing_country
FROM online_retail;

-- 2. Invalid sales values (expected to be zero in the cleaned positive-sales table)
SELECT
    SUM(quantity <= 0) AS non_positive_quantity_rows,
    SUM(unit_price <= 0) AS non_positive_unit_price_rows
FROM online_retail;

-- 3. Duplicate invoice-item combinations for review, not automatic deletion
SELECT invoice_no, stock_code, COUNT(*) AS duplicate_line_count
FROM online_retail
GROUP BY invoice_no, stock_code
HAVING COUNT(*) > 1
ORDER BY duplicate_line_count DESC;

-- 4. Date coverage
SELECT MIN(invoice_date) AS first_invoice_date,
       MAX(invoice_date) AS last_invoice_date
FROM online_retail;

-- Duplicate combinations are flagged for investigation. They are not
-- automatically deleted because repeated product lines may be legitimate.
