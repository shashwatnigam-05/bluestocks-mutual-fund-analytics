# Bluestock Mutual Fund Analytics Platform

End-to-end mutual fund analytics capstone using the 10 supplied CSV datasets.

## Project structure
- `data/raw/`: original supplied CSV datasets (kept unchanged)
- `data/processed/`: generated inventories and cleaned outputs
- `scripts/`: reusable Python scripts
- `notebooks/`: EDA and performance analysis notebooks
- `sql/`: database schema and analytical queries
- `dashboard/`: interactive dashboard application
- `reports/`: final report and presentation

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate        # macOS/Linux
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Day 1: inspect all datasets
```bash
python scripts/data_ingestion.py
```
This prints each dataset's shape, columns, dtypes, missing values, duplicates, and sample rows.
It also writes `data/processed/data_inventory.json`.

## Optional live NAV fetch
```bash
python scripts/live_nav_fetch.py 125497
```

## Important data practice
The files in `data/raw/` are source inputs. Do not overwrite them. All cleaning and
derived outputs should be written under `data/processed/`.

## Disclaimer
Educational analytics only; not investment advice. Mutual fund investments are subject to market risks.
