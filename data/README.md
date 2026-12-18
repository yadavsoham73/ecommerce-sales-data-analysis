# Dataset

## Source: UCI Online Retail

We use the **Online Retail** transaction dataset from the UCI Machine Learning Repository.

- Official dataset page: https://archive.ics.uci.edu/dataset/352/online+retail
- Dataset DOI: https://doi.org/10.24432/C5BW33
- Original publisher citation: Chen, D. (2015). *Online Retail* [Dataset]. UCI Machine Learning Repository.
- License: Creative Commons Attribution 4.0 International (CC BY 4.0)
- Period covered: 1 December 2010 to 9 December 2011
- Published size: 541,909 transaction-line records
- Original file: `Online Retail.xlsx`

The data describes transactions from a UK-based, non-store online retailer. Monetary values are in **pounds sterling (GBP)**.

## Download

From the repository root, run:

```bash
python python/01_download_and_inspect.py
```

The script downloads the source archive from UCI and extracts the workbook to `data/raw/Online Retail.xlsx`.

## Important data notes

- An `InvoiceNo` beginning with `C` indicates a cancellation.
- Each row is an item line, not necessarily a complete order.
- `CustomerID` may be missing in some rows in the actual file; we will measure and document missingness during profiling.
- Negative quantities and zero/negative prices must be inspected before deciding how to treat them.
- The raw source file is not committed to GitHub. The download script makes the workflow reproducible.

Do not interpret cleaned-data metrics as original-source facts. All exclusions and transformations will be documented in the cleaning stage.
