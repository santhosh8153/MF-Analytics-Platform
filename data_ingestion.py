
from pathlib import Path
import pandas as pd

# Dataset folder
DATA_FOLDER = Path("data/raw")

# Expected dataset names (suffixes)
dataset_names = [
    "01_fund_master.csv",
    "02_nav_history.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "07_scheme_performance.csv",
    "08_investor_transactions.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv"
]

datasets = {}

print("\nMUTUAL FUND ANALYTICS - DATA INGESTION")
print("=" * 60)

for expected_name in dataset_names:

    # Find file even if it has a random prefix
    matching_files = list(DATA_FOLDER.glob("*" + expected_name))

    if not matching_files:
        print("\nFILE NOT FOUND:", expected_name)
        continue

    file_path = matching_files[0]

    print("\n" + "=" * 60)
    print("DATASET:", file_path.name)
    print("=" * 60)

    try:
        df = pd.read_csv(file_path)
        datasets[expected_name] = df

        print("\nSHAPE (Rows, Columns):")
        print(df.shape)

        print("\nDATA TYPES:")
        print(df.dtypes)

        print("\nFIRST 5 ROWS:")
        print(df.head())

        print("\nMISSING VALUES:")
        print(df.isnull().sum())

    except Exception as error:
        print("ERROR:", error)

print("\n" + "=" * 60)
print("DATA INGESTION COMPLETED")
print("Successfully loaded:", len(datasets), "out of 10 datasets")
print("=" * 60)
