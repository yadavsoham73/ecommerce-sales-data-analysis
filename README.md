# E-Commerce Sales Data Analysis

An end-to-end data analytics portfolio project using **Excel, MySQL, Python, and Power BI** to explore e-commerce sales data and communicate business insights.

## Project goals

- Inspect and clean raw transaction data.
- Store and query the data using MySQL.
- Perform exploratory data analysis and validation with Python.
- Build an interactive Power BI dashboard.
- Present findings and recommendations based on the actual analysis.

## Tools

| Tool | Purpose |
|---|---|
| Microsoft Excel | Initial inspection and data cleaning |
| MySQL | Data storage and SQL analysis |
| Python (Pandas, Matplotlib) | Exploratory analysis, validation, and charts |
| Power BI | Interactive business dashboard |

## Repository structure

```text
ecommerce-sales-data-analysis/
├── data/
│   ├── raw/
│   └── processed/
├── sql/
├── notebooks/
├── python/
├── powerbi/
├── reports/
└── README.md
```

## Analysis questions

1. What is the overall sales revenue and order volume?
2. How does revenue change month over month?
3. Which product categories and products contribute the most revenue?
4. Which regions or customer segments perform best?
5. What is the average order value?
6. Are there patterns in order status, returns, or cancellations (if those fields exist in the dataset)?

## Quick start

Requires Python 3.10 or later.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\\Scripts\\Activate.ps1
# macOS/Linux:
# source .venv/bin/activate

python -m pip install -r requirements.txt
python python/01_download_and_inspect.py
python python/02_clean_data.py
python python/03_exploratory_analysis.py
```

The scripts download the source workbook, profile it, create a cleaned sales-line CSV, export an exclusion audit, and generate first-pass KPI and chart outputs. Generated data and reports are kept locally and are not committed to GitHub.

## Workflow

1. Download and profile the public UCI dataset.
2. Inspect source fields and data quality in Excel.
3. Clean and validate sales lines using the documented Python rules.
4. Load the processed CSV into MySQL and run the SQL analysis.
5. Cross-check KPIs and trends with Python.
6. Build the Power BI dashboard from the validated data.
7. Add screenshots, methodology, and findings after execution.

## Project status

**In progress — setup stage.** Dataset selection, cleaning, analysis, and dashboard development will be documented here as they are completed.

> Results and business recommendations will be added only after the analysis is run on the selected dataset. No sample metrics are presented as real findings.

## How to use this repository

The detailed setup and execution instructions will be added as each project stage is completed. Start with the SQL scripts and Python workflow once the dataset and schema are finalized.
