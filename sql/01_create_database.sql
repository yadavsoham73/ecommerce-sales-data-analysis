-- E-Commerce Sales Data Analysis
-- MySQL 8.0+
-- The raw source is one row per invoice item line.

CREATE DATABASE IF NOT EXISTS ecommerce_sales;
USE ecommerce_sales;

CREATE TABLE IF NOT EXISTS online_retail (
    invoice_no   VARCHAR(20),
    stock_code   VARCHAR(20),
    description  VARCHAR(255),
    quantity     INT,
    invoice_date DATETIME,
    unit_price   DECIMAL(10, 2),
    customer_id  VARCHAR(20),
    country      VARCHAR(100),
    line_total   DECIMAL(12, 2)
);

-- After the cleaning stage, import the processed CSV into this table.
-- Keep invoice_no and stock_code as text: they are identifiers, not measures.
