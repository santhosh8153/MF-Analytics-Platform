
import pandas as pd
from pathlib import Path

RAW = Path("data/raw")

def get_file(pattern):
    files = list(RAW.glob(pattern))
    if not files:
        raise FileNotFoundError(pattern)
    return files[0]

# 1. NAV History
nav = pd.read_csv(get_file("*02_nav_history.csv"))

print("\n===== NAV HISTORY =====")
print("Invalid dates:", pd.to_datetime(nav["date"], errors="coerce").isna().sum())
print("NAV <= 0:", (nav["nav"] <= 0).sum())
print("Duplicate scheme/date:",
      nav.duplicated(["amfi_code", "date"]).sum())

# 2. Investor Transactions
txn = pd.read_csv(get_file("*08_investor_transactions.csv"))

print("\n===== INVESTOR TRANSACTIONS =====")
print("Transaction types:")
print(txn["transaction_type"].value_counts(dropna=False))

print("\nKYC status values:")
print(txn["kyc_status"].value_counts(dropna=False))

print("\nInvalid dates:",
      pd.to_datetime(txn["transaction_date"], errors="coerce").isna().sum())

print("Amount <= 0:", (txn["amount_inr"] <= 0).sum())

# 3. Scheme Performance
perf = pd.read_csv(get_file("*07_scheme_performance.csv"))

print("\n===== SCHEME PERFORMANCE =====")

return_cols = [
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

for col in return_cols:
    values = pd.to_numeric(perf[col], errors="coerce")
    print(
        f"{col}: invalid={values.isna().sum()}, "
        f"min={values.min()}, max={values.max()}"
    )

print("\nExpense ratio:")
print(perf["expense_ratio_pct"].describe())
print("Below 0.1%:",
      (perf["expense_ratio_pct"] < 0.1).sum())
print("Above 2.5%:",
      (perf["expense_ratio_pct"] > 2.5).sum())

# 4. Monthly SIP inflows
sip = pd.read_csv(get_file("*04_monthly_sip_inflows.csv"))

print("\n===== SIP DATA =====")
print("Missing YoY growth:", sip["yoy_growth_pct"].isna().sum())
print(sip[["month", "yoy_growth_pct"]].head(15).to_string(index=False))
