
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


# Load datasets
fund_master = pd.read_csv(find_csv("01_fund_master.csv"))
nav_history = pd.read_csv(find_csv("02_nav_history.csv"))

# Convert scheme codes to numeric values
fund_codes = set(
    pd.to_numeric(fund_master["amfi_code"], errors="coerce")
    .dropna().astype(int)
)

nav_codes = set(
    pd.to_numeric(nav_history["amfi_code"], errors="coerce")
    .dropna().astype(int)
)

# Compare scheme codes
matched_codes = fund_codes.intersection(nav_codes)
missing_codes = sorted(fund_codes - nav_codes)
extra_codes = sorted(nav_codes - fund_codes)

print("=" * 55)
print("AMFI SCHEME CODE VALIDATION")
print("=" * 55)

print("\n1. FUND MASTER DETAILS")
print("Total schemes:", len(fund_codes))

print("\n2. NAV HISTORY DETAILS")
print("Unique NAV scheme codes:", len(nav_codes))

print("\n3. VALIDATION RESULTS")
print("Matched scheme codes:", len(matched_codes))
print("Missing scheme codes:", len(missing_codes))
print("Extra scheme codes in NAV history:", len(extra_codes))

print("\n4. MISSING SCHEME CODES")
print(missing_codes if missing_codes else "None")

print("\n5. DUPLICATE CHECK")
print("Duplicate rows in fund master:", fund_master.duplicated().sum())
print("Duplicate rows in NAV history:", nav_history.duplicated().sum())

print("\n6. DATA QUALITY SUMMARY")
if not missing_codes:
    print("SUCCESS: All fund master scheme codes exist in NAV history.")
else:
    print("WARNING: Some fund master scheme codes are missing in NAV history.")

print("\nAMFI VALIDATION COMPLETED!")
