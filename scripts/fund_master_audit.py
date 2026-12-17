
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"

funds = pd.read_csv(RAW / "01_fund_master.csv")
nav = pd.read_csv(RAW / "02_nav_history.csv")

print("\n--- FUND HOUSE ---")
print(funds["fund_house"].unique())

print("\n--- CATEGORIES ---")
print(funds["category"].unique())

print("\n--- SUB CATEGORIES ---")
print(funds["sub_category"].unique())

print("\n--- RISK GRADES ---")
print(funds["risk_category"].unique())

print("\n--- PLAN TYPES ---")
print(funds["plan"].unique())

print("\n--- FUND MASTER SUMMARY ---")
print(funds.describe(include="all").to_string())

# AMFI code validation
fund_codes = set(funds["amfi_code"].dropna())
nav_codes = set(nav["amfi_code"].dropna())

missing_codes = fund_codes - nav_codes
matched_codes = fund_codes & nav_codes

print("\n--- AMFI CODE VALIDATION ---")
print("Fund master codes:", len(fund_codes))
print("NAV history codes:", len(nav_codes))
print("Matched codes:", len(matched_codes))
print("Missing codes:", len(missing_codes))
print("Missing AMFI codes:", sorted(missing_codes))

# Save report
report = pd.DataFrame({
    "amfi_code": sorted(fund_codes),
    "exists_in_nav": [
        code in nav_codes for code in sorted(fund_codes)
    ]
})

output = ROOT / "data" / "processed" / "amfi_code_validation.csv"
report.to_csv(output, index=False)

print("\nValidation saved to:", output)
