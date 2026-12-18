import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data" / "processed" / "cleaned"
DB_PATH = BASE_DIR / "data" / "processed" / "bluestock_mf.db"

DATASETS = {
    "fund_master": "fund_master_cleaned.csv",
    "nav_history": "nav_history_cleaned.csv",
    "aum_by_fund_house": "aum_by_fund_house_cleaned.csv",
    "monthly_sip_inflows": "monthly_sip_inflows_cleaned.csv",
    "category_inflows": "category_inflows_cleaned.csv",
    "industry_folio_count": "industry_folio_count_cleaned.csv",
    "scheme_performance": "scheme_performance_cleaned.csv",
    "investor_transactions": "investor_transactions_cleaned.csv",
    "portfolio_holdings": "portfolio_holdings_cleaned.csv",
    "benchmark_indices": "benchmark_indices_cleaned.csv",
}


def load_database():
    connection = sqlite3.connect(DB_PATH)

    try:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.execute("BEGIN IMMEDIATE")

        # Remove the earlier partial import.
        connection.execute("DELETE FROM nav_history")
        connection.execute("DELETE FROM fund_master")

        for table_name, filename in DATASETS.items():
            file_path = DATA_DIR / filename

            if not file_path.exists():
                raise FileNotFoundError(file_path)

            df = pd.read_csv(file_path)

            expected_columns = [
                row[1] for row in connection.execute(
                    f"PRAGMA table_info({table_name})"
                ).fetchall()
            ]

            if set(df.columns) != set(expected_columns):
                raise ValueError(
                    f"Column mismatch in {filename}. "
                    f"Expected {expected_columns}, got {list(df.columns)}"
                )

            df = df[expected_columns]
            df = df.astype(object).where(pd.notna(df), None)

            columns = ", ".join(f'"{col}"' for col in expected_columns)
            placeholders = ", ".join("?" for _ in expected_columns)

            sql = (
                f'INSERT INTO "{table_name}" ({columns}) '
                f"VALUES ({placeholders})"
            )

            records = [
                tuple(
                    value.item() if hasattr(value, "item") else value
                    for value in row
                )
                for row in df.itertuples(index=False, name=None)
            ]

            connection.executemany(sql, records)

            print(f"{table_name}: {len(records):,} records loaded")

        connection.commit()
        print("\nAll 10 datasets loaded successfully.")

    except Exception:
        connection.rollback()
        print("\nImport failed. All database changes rolled back.")
        raise

    finally:
        connection.close()


if __name__ == "__main__":
    load_database()
