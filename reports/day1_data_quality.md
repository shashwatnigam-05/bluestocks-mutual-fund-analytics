DAY 1 – DATA INGESTION AND QUALITY REPORT

1. Overview

Day 1 of the Bluestock Fintech Mutual Fund Analytics Capstone was focused on setting up the project environment, organizing the datasets, performing initial data checks, and collecting additional mutual fund NAV data.

The main objective was to prepare the data required for the upcoming analysis and dashboard development.

2. Environment Setup

The project was set up on macOS using Visual Studio Code and Python 3.13.0.

A separate Python virtual environment was created to manage the project dependencies. The required libraries were installed, and the project folder structure was organized.

The following scripts were created:
- data_ingestion.py
- fund_master_audit.py
- live_nav_fetch.py

The .gitignore file was also configured to avoid including unnecessary files in version control.

3. Dataset Ingestion

A total of 10 CSV datasets were provided and stored in the data/raw/ folder.

Fund Master: 40 records
NAV History: 46,000 records
AUM by Fund House: 90 records
Monthly SIP Inflows: 48 records
Category Inflows: 144 records
Industry Folio Count: 21 records
Scheme Performance: 40 records
Investor Transactions: 32,778 records
Portfolio Holdings: 322 records
Benchmark Indices: 8,050 records

Total records ingested: 87,533

All 10 datasets were successfully loaded. The original files were kept unchanged so that the source data remains available for future reference.

4. Initial Data Quality Checks

An initial inspection was carried out to check for duplicate records and missing values.

No duplicate rows were found in the supplied datasets.

Twelve missing values were identified in the yoy_growth_pct column of the Monthly SIP Inflows dataset. These values were left unchanged because missing year-on-year growth information should not be treated as zero growth.

The supplied NAV History dataset did not contain any missing NAV values.

These checks provided an initial understanding of the data. More detailed validation will be carried out during the data preparation stage.

5. Fund Master Audit and AMFI Code Validation

The Fund Master dataset was examined to understand the available mutual fund schemes and their details.

The dataset contained 10 fund houses, 2 main categories (Equity and Debt), 12 subcategories, 5 risk grades, and 2 plan types (Direct and Regular).

There were 40 unique scheme codes in the Fund Master dataset. These codes were compared with the scheme codes available in the NAV History dataset.

Results:

Fund Master unique scheme codes: 40
NAV History unique scheme codes: 40
Matching scheme codes: 40
Missing matches: 0

All 40 scheme codes were successfully matched.

The validation results were saved in data/processed/amfi_code_validation.csv.

6. Live NAV Data Collection

Additional NAV history was collected from AMFI for six selected mutual fund schemes.

Scheme Code 125497: 3,228 records
Scheme Code 119551: 3,371 records
Scheme Code 120503: 3,443 records
Scheme Code 118632: 3,434 records
Scheme Code 119092: 3,700 records
Scheme Code 120841: 3,437 records

Total additional NAV records collected: 20,613

Each scheme's data was saved separately in the data/raw/ folder using the live_nav_<scheme_code>.csv naming format.

The newly collected records were kept separate from the original NAV History dataset.

7. Day 1 Outcome

The initial data setup and ingestion work was completed successfully.

All 10 supplied datasets were loaded, the initial data quality checks were performed, and the Fund Master scheme codes were validated against the NAV History dataset.

Additional NAV history was also collected for six selected schemes.

The project now has the required initial data foundation to move forward with data preparation and exploratory data analysis.

8. Further Work

The current quality checks are preliminary. More detailed checks for incorrect data types, inconsistent formats, invalid values, and other data issues will be carried out in the next stages of the project.

The original datasets will continue to be preserved, and any cleaned or processed data will be stored separately.