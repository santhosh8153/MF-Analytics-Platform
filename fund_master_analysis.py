
import pandas as pd
from pathlib import Path

DATA_FOLDER = Path("data/raw")

def find_csv(filename):
    matches = list(DATA_FOLDER.glob(f"*{filename}"))

    if len(matches) != 1:
        raise FileNotFoundError(
            f"Expected one file ending with {filename}, found: {matches}"
        )

    return matches[0]


fund_master = pd.read_csv(find_csv("01_fund_master.csv"))

scheme_performance = pd.read_csv(
    find_csv("07_scheme_performance.csv")
)

print("=" * 60)
print("MUTUAL FUND MASTER DATA ANALYSIS")
print("=" * 60)

print("\n1. UNIQUE FUND HOUSES")
print(fund_master["fund_house"].dropna().unique())
print("Total fund houses:", fund_master["fund_house"].nunique())

print("\n2. UNIQUE CATEGORIES")
print(fund_master["category"].dropna().unique())

print("\n3. UNIQUE SUB-CATEGORIES")
print(fund_master["sub_category"].dropna().unique())

print("\n4. RISK CATEGORIES")
print(fund_master["risk_category"].dropna().unique())

print("\n5. RISK GRADES")
print(scheme_performance["risk_grade"].dropna().unique())

print("\n6. AMFI SCHEME CODE DETAILS")
print("Total schemes:", fund_master["amfi_code"].nunique())
print("AMFI codes:")
print(fund_master["amfi_code"].tolist())

print("\n7. FUND MASTER SUMMARY")
print("Total records:", len(fund_master))
print("Total columns:", len(fund_master.columns))
print("Unique fund houses:", fund_master["fund_house"].nunique())
print("Unique categories:", fund_master["category"].nunique())
print("Unique sub-categories:", fund_master["sub_category"].nunique())

print("\nFUND MASTER ANALYSIS COMPLETED!")
