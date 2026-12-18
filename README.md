# E-Commerce Sales Data Analysis

A portfolio project that turns historical online-retail transactions into sales-performance insights using **Python, MySQL, Excel, and Power BI**.

The project demonstrates a practical analytics workflow: inspect source data, define cleaning rules, prepare a trustworthy sales dataset, analyse revenue and product/geography performance, and document the business metrics.

## Project at a glance

| Item | Details |
|---|---|
| Dataset | UCI Online Retail |
| Period covered | 1 December 2010 – 9 December 2011 |
| Currency | GBP (£) |
| Source records | 541,909 |
| Main tools | Python, MySQL, Excel, Power BI |
| Current status | Analysis pipeline and supporting documentation published; interactive Power BI report still to be completed |

**Selected results from the cleaned positive-sales dataset**

| KPI | Result |
|---|---:|
| Positive sales revenue | **£10,666,684.54** |
| Sales transaction lines | **530,104** |
| Unique invoices | **19,962** |
| Unique products | **3,922** |
| Identified customers | **4,338** |

> Revenue is the sum of retained positive-quantity, positive-price sales lines after the documented exclusions. It should not be interpreted as audited net accounting revenue. Customer counts include only records with a CustomerID.

## Business questions

- How does sales revenue change month by month?
- Which countries contribute the most revenue?
- Which products generate the highest sales value?
- How many sales lines, invoices, products, and identified customers are represented?
- What is the average invoice value under the project's positive-sales rules?
- Which data-quality issues need to be disclosed before interpreting the results?

## Tools and responsibilities

| Tool | How it is used |
|---|---|
| Python (Pandas, Matplotlib) | Source inspection, cleaning, validation, KPI summaries, and exploratory charts |
| MySQL | Database schema, data-quality checks, and business analysis queries |
| Microsoft Excel | Documented data-inspection and cleaning workflow |
| Power BI | DAX measures and a dashboard plan for sales, product, geography, and customer analysis |

## Repository structure

```text
ecommerce-sales-data-analysis/
├── .github/
│   └── workflows/
│       └── analysis.yml
├── data/
│   ├── DATA_DICTIONARY.md
│   └── README.md
├── docs/
│   └── EXCEL_CLEANING_GUIDE.md
├── powerbi/
│   ├── README.md
│   └── measures.dax
├── python/
│   ├── 01_download_and_inspect.py
│   ├── 02_clean_data.py
│   └── 03_exploratory_analysis.py
├── sql/
│   ├── 01_create_database.sql
│   ├── 02_analysis_queries.sql
│   ├── 03_data_quality_checks.sql
│   └── README.md
├── requirements.txt
└── README.md
```

## Run the Python pipeline

### 1. Clone the repository

```bash
git clone https://github.com/yadavsoham73/ecommerce-sales-data-analysis.git
cd ecommerce-sales-data-analysis
```

### 2. Create and activate a virtual environment

**Windows PowerShell**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Run the scripts in order

```bash
python python/01_download_and_inspect.py
python python/02_clean_data.py
python python/03_exploratory_analysis.py
```

The scripts download and inspect the source workbook, create a cleaned sales-line CSV, write an exclusion audit and cleaning summary, and generate KPI and exploratory-analysis outputs. Generated datasets and reports are kept out of the Git repository; the GitHub Actions workflow uploads the run outputs as a downloadable workflow artifact.

## Data preparation rules

The cleaning script applies these documented rules:

- Exclude cancellation invoices whose InvoiceNo begins with `C`.
- Exclude rows with missing or non-positive Quantity or UnitPrice.
- Exclude rows with invalid invoice dates or missing invoice/product identifiers.
- Retain rows with a missing CustomerID for sales-level analysis, while flagging them. Do not use those rows for identified-customer counts.
- Calculate line revenue as `Quantity × UnitPrice`.
- Preserve an exclusion audit so that removed rows and reasons can be reviewed.

See [Data Dictionary and Metric Rules](data/DATA_DICTIONARY.md) for field definitions and metric caveats.

## MySQL analysis

1. Run [sql/01_create_database.sql](sql/01_create_database.sql) in MySQL Workbench.
2. Generate the cleaned CSV by running the Python pipeline.
3. Import `data/processed/online_retail_clean.csv` into the `ecommerce_sales.online_retail` table using the steps in [sql/README.md](sql/README.md).
4. Run [sql/03_data_quality_checks.sql](sql/03_data_quality_checks.sql).
5. Run [sql/02_analysis_queries.sql](sql/02_analysis_queries.sql) for coverage, monthly revenue, country performance, top products, and average invoice value.

## Power BI status

The repository currently contains:
- DAX measures in [powerbi/measures.dax](powerbi/measures.dax).
- A report structure, recommended visuals, model guidance, and KPI definitions in [powerbi/README.md](powerbi/README.md).

**The interactive Power BI `.pbix` file and final dashboard screenshots are not yet included.** They should be added after the report is built and its measures are checked against the cleaned dataset.

## Automated analysis

The GitHub Actions workflow in `.github/workflows/analysis.yml` runs the three Python scripts when changes are pushed to `main` or when manually started. It uploads the generated reports, figures, and processed CSV as a workflow artifact.

## Dataset and attribution

Chen, D. (2015). *Online Retail* [Dataset]. UCI Machine Learning Repository.

- [Dataset page](https://archive.ics.uci.edu/dataset/352/online+retail)
- [DOI](https://doi.org/10.24432/C5BW33)
- Licence: CC BY 4.0

This is historical data from one online retailer during 2010–2011. The findings describe this dataset and should not be presented as current e-commerce market trends or as representative of all retailers.

## Project status and next steps

- [x] Dataset selected and source documented
- [x] Python inspection, cleaning, audit, and exploratory-analysis scripts
- [x] MySQL schema, analysis queries, and data-quality checks
- [x] Excel cleaning guide and data dictionary
- [x] Power BI DAX measures and dashboard plan
- [ ] Build and validate the interactive Power BI dashboard
- [ ] Add dashboard screenshots and a concise findings/recommendations section
