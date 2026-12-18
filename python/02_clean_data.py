"""Clean UCI Online Retail data without modifying the raw source.

Run after python/01_download_and_inspect.py:
    python python/02_clean_data.py

Policy:
- Preserve the raw workbook unchanged.
- Exclude cancellation invoices (InvoiceNo starts with C, case-insensitive).
- Exclude non-positive quantities and unit prices from the positive-sales fact table.
- Keep rows with missing CustomerID for sales/product/country analysis; customer-level
  analysis must use only rows with a known CustomerID.
- Record excluded rows and reasons in a separate audit CSV.
"""

from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data" / "raw" / "Online Retail.xlsx"
PROCESSED_DIR = ROOT / "data" / "processed"
REPORTS_DIR = ROOT / "reports"

RENAME_COLUMNS = {
    "InvoiceNo": "invoice_no", "StockCode": "stock_code",
    "Description": "description", "Quantity": "quantity",
    "InvoiceDate": "invoice_date", "UnitPrice": "unit_price",
    "CustomerID": "customer_id", "Country": "country",
}


def main() -> None:
    if not RAW_FILE.exists():
        raise FileNotFoundError(
            f"Raw workbook not found: {RAW_FILE}\n"
            "Run: python python/01_download_and_inspect.py"
        )

    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_excel(RAW_FILE, engine="openpyxl")

    missing_columns = set(RENAME_COLUMNS) - set(df.columns)
    if missing_columns:
        raise ValueError(f"Unexpected source schema; missing: {sorted(missing_columns)}")

    df = df.rename(columns=RENAME_COLUMNS)
    for column in ["invoice_no", "stock_code", "description", "country"]:
        df[column] = df[column].astype("string").str.strip()
    df["customer_id"] = df["customer_id"].astype("string").str.replace(r"\.0$", "", regex=True)
    df["quantity"] = pd.to_numeric(df["quantity"], errors="coerce")
    df["unit_price"] = pd.to_numeric(df["unit_price"], errors="coerce")
    df["invoice_date"] = pd.to_datetime(df["invoice_date"], errors="coerce")

    cancellation = df["invoice_no"].str.upper().str.startswith("C", na=False)
    invalid_quantity = df["quantity"].isna() | (df["quantity"] <= 0)
    invalid_price = df["unit_price"].isna() | (df["unit_price"] <= 0)
    invalid_date = df["invoice_date"].isna()
    missing_invoice = df["invoice_no"].isna() | (df["invoice_no"] == "")
    missing_stock = df["stock_code"].isna() | (df["stock_code"] == "")

    reason_lists = []
    for idx in df.index:
        reasons = []
        if cancellation.loc[idx]: reasons.append("cancellation_invoice")
        if invalid_quantity.loc[idx]: reasons.append("non_positive_or_missing_quantity")
        if invalid_price.loc[idx]: reasons.append("non_positive_or_missing_unit_price")
        if invalid_date.loc[idx]: reasons.append("invalid_invoice_date")
        if missing_invoice.loc[idx]: reasons.append("missing_invoice_number")
        if missing_stock.loc[idx]: reasons.append("missing_stock_code")
        reason_lists.append(";".join(reasons))

    df["exclusion_reason"] = reason_lists
    excluded = df.loc[df["exclusion_reason"] != ""].copy()
    included = df.loc[df["exclusion_reason"] == ""].copy()

    included["line_revenue_gbp"] = (included["quantity"] * included["unit_price"]).round(2)
    included["invoice_year"] = included["invoice_date"].dt.year
    included["invoice_month"] = included["invoice_date"].dt.month
    included["invoice_year_month"] = included["invoice_date"].dt.to_period("M").astype(str)
    included["has_customer_id"] = included["customer_id"].notna()

    clean_path = PROCESSED_DIR / "online_retail_clean.csv"
    audit_path = PROCESSED_DIR / "excluded_rows_audit.csv"
    summary_path = REPORTS_DIR / "cleaning_summary.json"
    included.drop(columns=["exclusion_reason"]).to_csv(clean_path, index=False)
    excluded.to_csv(audit_path, index=False)

    summary = {
        "source_rows": int(len(df)),
        "included_positive_sales_rows": int(len(included)),
        "excluded_rows": int(len(excluded)),
        "cancellation_invoice_rows": int(cancellation.sum()),
        "non_positive_or_missing_quantity_rows": int(invalid_quantity.sum()),
        "non_positive_or_missing_unit_price_rows": int(invalid_price.sum()),
        "invalid_date_rows": int(invalid_date.sum()),
        "included_rows_missing_customer_id": int(included["customer_id"].isna().sum()),
        "included_rows_missing_description": int(included["description"].isna().sum()),
        "included_rows_missing_country": int(included["country"].isna().sum()),
        "sales_date_min": str(included["invoice_date"].min()),
        "sales_date_max": str(included["invoice_date"].max()),
        "policy": "Exclude cancellations, non-positive/missing quantity or price, invalid dates, and missing invoice/stock identifiers. Retain and flag missing CustomerID."
    }
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print(json.dumps(summary, indent=2))
    print(f"\nClean data: {clean_path}")
    print(f"Excluded-row audit: {audit_path}")
    print(f"Cleaning summary: {summary_path}")


if __name__ == "__main__":
    main()
