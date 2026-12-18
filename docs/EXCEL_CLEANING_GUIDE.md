# Excel data preparation guide

This project keeps the original UCI workbook unchanged. The reproducible cleaning rules are implemented in Python; Excel is used to inspect and validate the data and to demonstrate spreadsheet skills.

## Open the source

1. Run `python python/01_download_and_inspect.py`.
2. Open `data/raw/Online Retail.xlsx` in Excel.
3. Confirm the eight source columns: InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country.
4. Convert the range to an Excel Table (Ctrl+T) and name it `RetailRaw`.

## Checks to perform

- Filter InvoiceNo values beginning with C to inspect cancellations.
- Filter Quantity values less than or equal to zero.
- Filter UnitPrice values less than or equal to zero.
- Check duplicate rows using Data > Remove Duplicates on a copy only.
- Check blank CustomerID values. Do not automatically delete these rows; they can still contribute to overall sales.
- Check InvoiceDate is recognized as a date/time.
- Add a temporary validation column `LineTotal` = Quantity * UnitPrice and compare a few rows with the Python output.

## Important

Do not overwrite the raw workbook. Keep a separate working copy if you perform manual Excel transformations. Record any manual change so the process remains reproducible. The Python cleaning script exports excluded rows and an audit summary.
