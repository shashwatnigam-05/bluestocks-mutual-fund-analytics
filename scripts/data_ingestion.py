"""
Bluestock Mutual Fund Analytics - Day 1 data ingestion.
Loads the 10 supplied CSV files, prints schema/shape samples, and writes
a machine-readable data quality inventory. Uses paths relative to this file.
"""
from pathlib import Path
import json
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

DATASETS = [
    "01_fund_master.csv",
    "02_nav_history.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "07_scheme_performance.csv",
    "08_investor_transactions.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv",
]

def inspect_dataset(path: Path) -> dict:
    df = pd.read_csv(path)
    print(f"\\n{'=' * 75}\\n{path.name}")
    print(f"Shape: {df.shape}")
    print("\\nDtypes:\\n", df.dtypes.to_string())
    print("\\nMissing values:\\n", df.isna().sum().to_string())
    print("\\nDuplicate rows:", int(df.duplicated().sum()))
    print("\\nPreview:\\n", df.head(3).to_string(index=False))
    return {
        "file": path.name,
        "rows": int(len(df)),
        "columns": int(len(df.columns)),
        "column_names": list(df.columns),
        "missing_values_total": int(df.isna().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
    }

def main():
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    inventory = []
    for filename in DATASETS:
        path = RAW_DIR / filename
        if not path.exists():
            raise FileNotFoundError(f"Required dataset not found: {path}")
        inventory.append(inspect_dataset(path))

    report_path = PROCESSED_DIR / "data_inventory.json"
    report_path.write_text(json.dumps(inventory, indent=2), encoding="utf-8")
    print(f"\\nIngestion inspection complete. Inventory saved to: {report_path}")

if __name__ == "__main__":
    main()
