"""
Optional live NAV fetcher using mfapi.in.
Example: python scripts/live_nav_fetch.py 125497
"""
import sys
from pathlib import Path
import requests
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "raw"
API = "https://api.mfapi.in/mf/{}"

def main():
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python scripts/live_nav_fetch.py <scheme_code>")
    scheme_code = sys.argv[1]
    response = requests.get(API.format(scheme_code), timeout=30)
    response.raise_for_status()
    payload = response.json()
    if "data" not in payload:
        raise ValueError(f"Unexpected API response: {payload}")
    df = pd.DataFrame(payload["data"])
    df["date"] = pd.to_datetime(df["date"], dayfirst=True, errors="coerce")
    df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
    df = df.dropna(subset=["date", "nav"]).sort_values("date")
    target = OUT / f"live_nav_{scheme_code}.csv"
    df.to_csv(target, index=False)
    print(f"Saved {len(df):,} NAV records to {target}")

if __name__ == "__main__":
    main()
