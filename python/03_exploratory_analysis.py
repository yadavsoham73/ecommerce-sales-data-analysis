"""Create first-pass exploratory analysis outputs from the cleaned CSV.

Run:
    python python/03_exploratory_analysis.py
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "processed" / "online_retail_clean.csv"
REPORTS = ROOT / "reports"
FIGURES = REPORTS / "figures"


def main() -> None:
    if not INPUT.exists():
        raise FileNotFoundError("Run python python/02_clean_data.py before this script.")

    REPORTS.mkdir(parents=True, exist_ok=True)
    FIGURES.mkdir(parents=True, exist_ok=True)

    df = pd.read_csv(INPUT, parse_dates=["invoice_date"])
    if df.empty:
        raise ValueError("Cleaned dataset is empty; inspect the cleaning audit.")

    df["sales_month"] = df["invoice_date"].dt.to_period("M").astype(str)
    monthly = (
        df.groupby("sales_month", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "revenue_gbp"})
    )
    monthly["revenue_gbp"] = monthly["revenue_gbp"].round(2)
    monthly.to_csv(REPORTS / "monthly_revenue.csv", index=False)

    country = (
        df.groupby("country", dropna=False, as_index=False)["line_total"]
        .sum()
        .sort_values("line_total", ascending=False)
        .rename(columns={"line_total": "revenue_gbp"})
    )
    country["revenue_gbp"] = country["revenue_gbp"].round(2)
    country.to_csv(REPORTS / "country_revenue.csv", index=False)

    invoice_values = df.groupby("invoice_no")["line_total"].sum()
    kpis = pd.DataFrame([
        ("sales_lines", int(len(df))),
        ("unique_invoices", int(df["invoice_no"].nunique())),
        ("unique_products", int(df["stock_code"].nunique())),
        ("unique_customers_with_id", int(df["customer_id"].nunique())),
        ("revenue_gbp", round(float(df["line_total"].sum()), 2)),
        ("average_invoice_value_gbp", round(float(invoice_values.mean()), 2)),
        ("rows_without_customer_id", int(df["customer_id"].isna().sum())),
    ], columns=["metric", "value"])
    kpis.to_csv(REPORTS / "kpi_summary.csv", index=False)

    plt.figure(figsize=(11, 5))
    plt.plot(monthly["sales_month"], monthly["revenue_gbp"], marker="o")
    plt.title("Monthly Sales Revenue")
    plt.xlabel("Month")
    plt.ylabel("Revenue (GBP)")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(FIGURES / "monthly_revenue.png", dpi=160)
    plt.close()

    print("Exploratory analysis complete.")
    print(kpis.to_string(index=False))
    print(f"Reports saved under: {REPORTS}")


if __name__ == "__main__":
    main()
