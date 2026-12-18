# Data Dictionary and Metric Rules

## Source columns

| Source field | Project field | Meaning | Handling |
|---|---|---|---|
| InvoiceNo | invoice_no | Invoice identifier; values beginning with C indicate cancellations | Text identifier; cancellation invoices excluded from positive-sales fact |
| StockCode | stock_code | Product identifier | Text identifier; never summed |
| Description | description | Product description | Trim whitespace; missing values reported |
| Quantity | quantity | Item quantity on invoice line | Numeric; positive values included |
| InvoiceDate | invoice_date | Invoice date and time | Parsed as datetime; invalid dates excluded |
| UnitPrice | unit_price | Unit price in GBP | Numeric; positive values included |
| CustomerID | customer_id | Customer identifier | Kept as text; missing values retained and flagged |
| Country | country | Customer country | Trim whitespace; missing values reported |

## Derived fields

- line_revenue_gbp = quantity * unit_price
- invoice_year = calendar year of invoice_date
- invoice_month = calendar month of invoice_date
- invoice_year_month = calendar year-month label
- has_customer_id = whether customer_id is present

## Metric definitions

- **Positive sales revenue:** Sum of line_revenue_gbp after the documented positive-sales cleaning policy. It is not a net accounting revenue figure.
- **Orders:** Distinct invoice numbers in the positive-sales fact table.
- **Units sold:** Sum of positive quantities in the positive-sales fact table.
- **Average order value (AOV):** Positive-sales revenue divided by distinct positive-sales invoices.
- **Identified customers:** Distinct non-null customer IDs. Rows without a customer ID remain available for non-customer-level analysis.
- **Cancellation/return analysis:** Use the raw source and excluded-row audit, not only the positive-sales fact. Cancellation invoices and negative quantities are excluded from the positive-sales table.

## Important limitations

This dataset represents a UK-based online retailer and covers a historical period in 2010–2011. Findings should not be described as current e-commerce market trends or generalized to all retailers.
