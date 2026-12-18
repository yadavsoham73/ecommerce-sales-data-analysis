# MySQL loading guide

1. Run `sql/01_create_database.sql` in MySQL Workbench.
2. Generate the cleaned file by running the Python scripts in the repository README.
3. In MySQL Workbench, right-click `ecommerce_sales.online_retail` and choose **Table Data Import Wizard**.
4. Select `data/processed/online_retail_clean.csv`.
5. Map the CSV columns to the table columns in this order:
   `invoice_no, stock_code, description, quantity, invoice_date, unit_price, customer_id, country, line_total`.
6. Finish the import, then run `sql/03_data_quality_checks.sql`.
7. Run `sql/02_analysis_queries.sql` for the analysis.

If the import wizard cannot parse timestamps, ensure the date field is interpreted as `YYYY-MM-DD HH:MM:SS`. Keep invoice and product identifiers as text. Do not import the raw workbook directly into the cleaned sales table.
