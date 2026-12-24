
from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine, event, text

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "processed"
SQL_DIR = BASE_DIR / "sql"
DB_PATH = BASE_DIR / "bluestock_mf.db"

engine = create_engine(f"sqlite:///{DB_PATH}")

# Enable foreign-key validation for every SQLite connection
@event.listens_for(engine, "connect")
def enable_foreign_keys(dbapi_connection, connection_record):
    cursor = dbapi_connection.cursor()
    cursor.execute("PRAGMA foreign_keys = ON")
    cursor.close()


def load_csv(filename):
    path = DATA_DIR / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing file: {path}")
    return pd.read_csv(path)


def make_date_id(series):
    dates = pd.to_datetime(series, errors="coerce")
    return dates.dt.strftime("%Y%m%d").astype("Int64")


# 1. Read all cleaned datasets
fund = load_csv("01_fund_master.csv")
nav = load_csv("02_nav_history.csv")
aum = load_csv("03_aum_by_fund_house.csv")
sip = load_csv("04_monthly_sip_inflows.csv")
category = load_csv("05_category_inflows.csv")
folios = load_csv("06_industry_folio_count.csv")
performance = load_csv("07_scheme_performance.csv")
transactions = load_csv("08_investor_transactions.csv")
holdings = load_csv("09_portfolio_holdings.csv")
benchmark = load_csv("10_benchmark_indices.csv")

print("All 10 cleaned CSV files loaded.")


# 2. Build the date dimension
date_sources = [
    nav["date"],
    transactions["transaction_date"],
    aum["date"],
    sip["month"],
    category["month"],
    folios["month"],
    holdings["portfolio_date"],
    benchmark["date"],
]

all_dates = pd.concat(
    [pd.to_datetime(s, errors="coerce") for s in date_sources],
    ignore_index=True
).dropna().dt.normalize().drop_duplicates().sort_values()

dim_date = pd.DataFrame({"full_date": all_dates.dt.strftime("%Y-%m-%d")})
dim_date["date_id"] = pd.to_numeric(
    dim_date["full_date"].str.replace("-", ""), errors="raise"
).astype("int64")

date_values = pd.to_datetime(dim_date["full_date"])
dim_date["year"] = date_values.dt.year
dim_date["quarter"] = date_values.dt.quarter
dim_date["month"] = date_values.dt.month
dim_date["month_name"] = date_values.dt.month_name()
dim_date["day"] = date_values.dt.day
dim_date["day_of_week"] = date_values.dt.day_name()

date_lookup = dict(zip(dim_date["full_date"], dim_date["date_id"]))


def add_date_id(df, source_column):
    result = df.copy()
    dates = pd.to_datetime(result[source_column], errors="coerce")
    full_dates = dates.dt.strftime("%Y-%m-%d")
    result["date_id"] = full_dates.map(date_lookup).astype("Int64")
    if result["date_id"].isna().any():
        raise ValueError(f"Some dates in {source_column} could not be mapped.")
    return result


# 3. Prepare dimension and fact tables
dim_fund = fund.copy()

fact_nav = add_date_id(nav, "date")
fact_nav = fact_nav[["amfi_code", "date_id", "nav"]]
fact_nav["amfi_code"] = fact_nav["amfi_code"].astype("int64")

fact_transactions = add_date_id(transactions, "transaction_date")
fact_transactions.insert(
    0, "transaction_id", range(1, len(fact_transactions) + 1)
)
fact_transactions = fact_transactions[
    [
        "transaction_id", "investor_id", "date_id", "amfi_code",
        "transaction_type", "amount_inr", "state", "city", "city_tier",
        "age_group", "gender", "annual_income_lakh",
        "payment_mode", "kyc_status"
    ]
]
fact_transactions["amfi_code"] = fact_transactions["amfi_code"].astype("int64")

fact_performance = performance[
    [
        "amfi_code", "return_1yr_pct", "return_3yr_pct",
        "return_5yr_pct", "benchmark_3yr_pct", "alpha", "beta",
        "sharpe_ratio", "sortino_ratio", "std_dev_ann_pct",
        "max_drawdown_pct", "aum_crore", "expense_ratio_pct",
        "morningstar_rating", "risk_grade",
        "return_anomaly_flag", "expense_ratio_flag"
    ]
].copy()

fact_performance["amfi_code"] = fact_performance["amfi_code"].astype("int64")
fact_performance["return_anomaly_flag"] = (
    fact_performance["return_anomaly_flag"].fillna(False).astype(int)
)
fact_performance["expense_ratio_flag"] = (
    fact_performance["expense_ratio_flag"].fillna(False).astype(int)
)

fact_aum = add_date_id(aum, "date")
fact_aum = fact_aum[
    ["date_id", "fund_house", "aum_lakh_crore", "aum_crore", "num_schemes"]
]


# 4. Create database tables from schema.sql
schema_path = SQL_DIR / "schema.sql"

if not schema_path.exists():
    raise FileNotFoundError("sql/schema.sql was not found.")

schema_sql = schema_path.read_text(encoding="utf-8")

with engine.begin() as connection:
    for statement in schema_sql.split(";"):
        if statement.strip():
            connection.exec_driver_sql(statement)

print("Database schema created.")


# 5. Load dimensions first, then fact tables
main_tables = {
    "dim_fund": dim_fund,
    "dim_date": dim_date,
    "fact_nav": fact_nav,
    "fact_transactions": fact_transactions,
    "fact_performance": fact_performance,
    "fact_aum": fact_aum,
}

for table_name, dataframe in main_tables.items():
    dataframe.to_sql(
        table_name,
        engine,
        if_exists="append",
        index=False,
        chunksize=5000
    )
    print(f"Loaded {len(dataframe):,} rows into {table_name}")


# 6. Load the five supporting datasets
supporting_tables = {
    "monthly_sip_inflows": sip,
    "category_inflows": category,
    "industry_folio_count": folios,
    "portfolio_holdings": holdings,
    "benchmark_indices": benchmark,
}

for table_name, dataframe in supporting_tables.items():
    dataframe.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False,
        chunksize=5000
    )
    print(f"Loaded {len(dataframe):,} rows into {table_name}")


# 7. Verify database row counts
print("\nDATABASE ROW COUNT VERIFICATION")

all_tables = list(main_tables.keys()) + list(supporting_tables.keys())

with engine.connect() as connection:
    for table_name in all_tables:
        count = connection.execute(
            text(f'SELECT COUNT(*) FROM "{table_name}"')
        ).scalar_one()
        print(f"{table_name}: {count:,} rows")

    fk_errors = connection.exec_driver_sql(
        "PRAGMA foreign_key_check"
    ).fetchall()

    if fk_errors:
        print("\nForeign-key errors:", fk_errors[:10])
    else:
        print("\nForeign-key check: PASSED")

print(f"\nDatabase created successfully: {DB_PATH}")

engine.dispose()
