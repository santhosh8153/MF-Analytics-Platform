
import pandas as pd
from pathlib import Path

RAW = Path("data/raw")
PROCESSED = Path("data/processed")
PROCESSED.mkdir(parents=True, exist_ok=True)


def load_csv(pattern):
    files = list(RAW.glob(pattern))
    if len(files) != 1:
        raise FileNotFoundError(
            f"Expected one file matching {pattern}, found {len(files)}"
        )
    return pd.read_csv(files[0])


def save_csv(df, filename, source_rows):
    df.to_csv(PROCESSED / filename, index=False)
    print(
        f"Saved {filename} | "
        f"Rows: {len(df)} | Source rows: {source_rows}"
    )


# --------------------------------------------------
# 1. FUND MASTER
# --------------------------------------------------
df = load_csv("*01_fund_master.csv")

df["launch_date"] = pd.to_datetime(
    df["launch_date"], errors="coerce"
)

df = df.drop_duplicates(subset=["amfi_code"])

save_csv(df, "01_fund_master.csv", 40)


# --------------------------------------------------
# 2. NAV HISTORY
# --------------------------------------------------
df = load_csv("*02_nav_history.csv")
source_rows = len(df)

df["date"] = pd.to_datetime(df["date"], errors="coerce")
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

df = df.sort_values(["amfi_code", "date"])

# Forward-fill only existing missing observations
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

df = df.drop_duplicates(
    subset=["amfi_code", "date"], keep="last"
)

df = df[
    df["date"].notna()
    & df["amfi_code"].notna()
    & df["nav"].notna()
    & (df["nav"] > 0)
]

save_csv(df, "02_nav_history.csv", source_rows)


# --------------------------------------------------
# 3. AUM BY FUND HOUSE
# --------------------------------------------------
df = load_csv("*03_aum_by_fund_house.csv")
source_rows = len(df)

df["date"] = pd.to_datetime(df["date"], errors="coerce")

df = df.drop_duplicates(
    subset=["date", "fund_house"]
)

df = df[df["date"].notna()]

save_csv(df, "03_aum_by_fund_house.csv", source_rows)


# --------------------------------------------------
# 4. MONTHLY SIP INFLOWS
# --------------------------------------------------
df = load_csv("*04_monthly_sip_inflows.csv")
source_rows = len(df)

df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

df["yoy_growth_pct"] = pd.to_numeric(
    df["yoy_growth_pct"], errors="coerce"
)

df = df.drop_duplicates(subset=["month"])
df = df[df["month"].notna()]

# Preserve first-year missing YoY values as NULL
save_csv(df, "04_monthly_sip_inflows.csv", source_rows)


# --------------------------------------------------
# 5. CATEGORY INFLOWS
# --------------------------------------------------
df = load_csv("*05_category_inflows.csv")
source_rows = len(df)

df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

df = df.drop_duplicates(subset=["month", "category"])
df = df[df["month"].notna()]

save_csv(df, "05_category_inflows.csv", source_rows)


# --------------------------------------------------
# 6. INDUSTRY FOLIO COUNT
# --------------------------------------------------
df = load_csv("*06_industry_folio_count.csv")
source_rows = len(df)

df["month"] = pd.to_datetime(
    df["month"], format="%Y-%m", errors="coerce"
)

df = df.drop_duplicates(subset=["month"])
df = df[df["month"].notna()]

save_csv(df, "06_industry_folio_count.csv", source_rows)


# --------------------------------------------------
# 7. SCHEME PERFORMANCE
# --------------------------------------------------
df = load_csv("*07_scheme_performance.csv")
source_rows = len(df)

performance_cols = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct"
]

for col in performance_cols:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["expense_ratio_pct"] = pd.to_numeric(
    df["expense_ratio_pct"], errors="coerce"
)

# Flag unusual return values without deleting them
df["return_anomaly_flag"] = (
    df[performance_cols].lt(-100)
    | df[performance_cols].gt(100)
).any(axis=1)

# Expense ratio validation
df["expense_ratio_flag"] = ~df[
    "expense_ratio_pct"
].between(0.1, 2.5, inclusive="both")

df = df.drop_duplicates(subset=["amfi_code"])

save_csv(df, "07_scheme_performance.csv", source_rows)


# --------------------------------------------------
# 8. INVESTOR TRANSACTIONS
# --------------------------------------------------
df = load_csv("*08_investor_transactions.csv")
source_rows = len(df)

df["transaction_date"] = pd.to_datetime(
    df["transaction_date"], errors="coerce"
)

df["transaction_type"] = (
    df["transaction_type"]
    .astype("string")
    .str.strip()
    .str.lower()
    .map({
        "sip": "SIP",
        "lumpsum": "Lumpsum",
        "lump sum": "Lumpsum",
        "redemption": "Redemption"
    })
)

df["kyc_status"] = (
    df["kyc_status"]
    .astype("string")
    .str.strip()
    .str.title()
)

df["amount_inr"] = pd.to_numeric(
    df["amount_inr"], errors="coerce"
)

# Validate permitted KYC statuses
valid_kyc = ["Verified", "Pending"]

df = df[
    df["transaction_date"].notna()
    & df["transaction_type"].notna()
    & df["kyc_status"].isin(valid_kyc)
    & df["amount_inr"].notna()
    & (df["amount_inr"] > 0)
]

df = df.drop_duplicates()

save_csv(df, "08_investor_transactions.csv", source_rows)


# --------------------------------------------------
# 9. PORTFOLIO HOLDINGS
# --------------------------------------------------
df = load_csv("*09_portfolio_holdings.csv")
source_rows = len(df)

df["portfolio_date"] = pd.to_datetime(
    df["portfolio_date"], errors="coerce"
)

df = df.drop_duplicates(
    subset=["amfi_code", "stock_symbol", "portfolio_date"]
)

df = df[df["portfolio_date"].notna()]

save_csv(df, "09_portfolio_holdings.csv", source_rows)


# --------------------------------------------------
# 10. BENCHMARK INDICES
# --------------------------------------------------
df = load_csv("*10_benchmark_indices.csv")
source_rows = len(df)

df["date"] = pd.to_datetime(
    df["date"], errors="coerce"
)

df["close_value"] = pd.to_numeric(
    df["close_value"], errors="coerce"
)

df = df.drop_duplicates(
    subset=["date", "index_name"]
)

df = df[
    df["date"].notna()
    & df["close_value"].notna()
    & (df["close_value"] > 0)
]

save_csv(df, "10_benchmark_indices.csv", source_rows)


# --------------------------------------------------
# FINAL VALIDATION
# --------------------------------------------------
print("\n" + "=" * 55)
print("DAY 2 DATA CLEANING COMPLETED")
print("=" * 55)

for file in sorted(PROCESSED.glob("*.csv")):
    cleaned = pd.read_csv(file)
    print(f"{file.name}: {len(cleaned)} rows")

print("\nTotal cleaned CSV files:", len(
    list(PROCESSED.glob("*.csv"))
))
