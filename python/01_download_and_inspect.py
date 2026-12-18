"""Download the UCI Online Retail workbook and produce an initial data profile.

Run from the repository root:
    python python/01_download_and_inspect.py
"""

from pathlib import Path
from zipfile import ZipFile
from io import BytesIO

import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw"
PROFILE_DIR = ROOT / "reports"
WORKBOOK_PATH = RAW_DIR / "Online Retail.xlsx"
UCI_ZIP_URL = "https://archive.ics.uci.edu/static/public/352/online+retail.zip"


def download_workbook() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)

    if WORKBOOK_PATH.exists():
        print(f"Workbook already exists: {WORKBOOK_PATH}")
        return

    print("Downloading the official UCI dataset archive...")
    response = requests.get(UCI_ZIP_URL, timeout=120)
    response.raise_for_status()

    with ZipFile(BytesIO(response.content)) as archive:
        candidates = [
            name for name in archive.namelist()
            if name.lower().endswith(".xlsx") and "online retail" in name.lower()
        ]
        if not candidates:
            raise FileNotFoundError(
                "Could not find the Online Retail Excel workbook in the UCI archive."
            )

        workbook_bytes = archive.read(candidates[0])
        WORKBOOK_PATH.write_bytes(workbook_bytes)

    print(f"Saved workbook: {WORKBOOK_PATH}")


def create_initial_profile() -> None:
    print("Reading workbook. This may take a little while...")
    df = pd.read_excel(WORKBOOK_PATH, engine="openpyxl")

    PROFILE_DIR.mkdir(parents=True, exist_ok=True)

    profile = pd.DataFrame({
        "column": df.columns,
        "data_type": [str(dtype) for dtype in df.dtypes],
        "missing_count": [int(value) for value in df.isna().sum()],
        "missing_percent": [
            round(float(value) * 100 / len(df), 2) for value in df.isna().sum()
        ],
        "distinct_values": [int(df[column].nunique(dropna=True)) for column in df.columns],
    })

    profile_path = PROFILE_DIR / "initial_data_profile.csv"
    profile.to_csv(profile_path, index=False)

    print("\n--- DATASET OVERVIEW ---")
    print(f"Rows: {len(df):,}")
    print(f"Columns: {len(df.columns):,}")
    print(f"Date range: {df['InvoiceDate'].min()} to {df['InvoiceDate'].max()}")
    print("\n--- COLUMN PROFILE ---")
    print(profile.to_string(index=False))
    print(f"\nProfile saved to: {profile_path}")


if __name__ == "__main__":
    download_workbook()
    create_initial_profile()
