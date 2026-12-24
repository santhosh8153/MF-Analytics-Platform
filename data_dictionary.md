
# Mutual Fund Analytics Platform
## Data Dictionary

### 1. Project Overview
This project analyses Indian mutual fund data using Python, Pandas, SQLite and SQL.

- Database: bluestock_mf.db
- Source datasets: 10 CSV files
- Original source references: AMFI India, mfapi.in and Bluestock-provided datasets.
- Total source records: 87,533
- Database tables: 11

### 2. Dataset Dictionary

#### 01. Fund Master
| Column | Data Type | Description |
|---|---|---|
| amfi_code | Integer | Unique mutual fund scheme identifier |
| fund_house | String | Asset management company |
| scheme_name | String | Mutual fund scheme name |
| category | String | Main fund category |
| sub_category | String | Fund subcategory |
| plan | String | Investment plan |
| launch_date | Date | Scheme launch date |
| benchmark | String | Benchmark index |
| expense_ratio_pct | Float | Annual expense ratio percentage |
| exit_load_pct | Float | Exit load percentage |
| min_sip_amount | Float | Minimum SIP investment |
| min_lumpsum_amount | Float | Minimum lump-sum investment |
| fund_manager | String | Fund manager name |
| risk_category | String | Scheme risk classification |
| sebi_category_code | String | SEBI category identifier |

#### 02. NAV History
| Column | Data Type | Description |
|---|---|---|
| amfi_code | Integer | Scheme identifier |
| date | Date | NAV recording date |
| nav | Float | Net Asset Value |

#### 03. AUM by Fund House
| Column | Data Type | Description |
|---|---|---|
| date | Date | Reporting date |
| fund_house | String | Asset management company |
| aum_lakh_crore | Float | Assets under management in lakh crore |
| aum_crore | Float | Assets under management in crore |
| num_schemes | Integer | Number of schemes |

#### 04. Monthly SIP Inflows
| Column | Data Type | Description |
|---|---|---|
| month | Date | Reporting month |
| sip_inflow_crore | Float | Monthly SIP inflow in crore |
| active_sip_accounts_crore | Float | Active SIP accounts in crore |
| new_sip_accounts_lakh | Float | New SIP accounts in lakh |
| sip_aum_lakh_crore | Float | SIP AUM in lakh crore |
| yoy_growth_pct | Float | Year-on-year growth percentage |

#### 05. Category Inflows
| Column | Data Type | Description |
|---|---|---|
| month | Date | Reporting month |
| category | String | Mutual fund category |
| net_inflow_crore | Float | Net investment inflow in crore |

#### 06. Industry Folio Count
| Column | Data Type | Description |
|---|---|---|
| month | Date | Reporting month |
| total_folios_crore | Float | Total folios in crore |
| equity_folios_crore | Float | Equity folios in crore |
| debt_folios_crore | Float | Debt folios in crore |
| hybrid_folios_crore | Float | Hybrid folios in crore |
| others_folios_crore | Float | Other folios in crore |

#### 07. Scheme Performance
| Column | Data Type | Description |
|---|---|---|
| amfi_code | Integer | Scheme identifier |
| scheme_name | String | Scheme name |
| fund_house | String | Asset management company |
| category | String | Scheme category |
| plan | String | Investment plan |
| return_1yr_pct | Float | One-year return percentage |
| return_3yr_pct | Float | Three-year return percentage |
| return_5yr_pct | Float | Five-year return percentage |
| benchmark_3yr_pct | Float | Three-year benchmark return |
| alpha | Float | Excess return measure |
| beta | Float | Market sensitivity measure |
| sharpe_ratio | Float | Risk-adjusted return measure |
| sortino_ratio | Float | Downside-risk-adjusted return |
| std_dev_ann_pct | Float | Annualised standard deviation |
| max_drawdown_pct | Float | Maximum observed drawdown |
| aum_crore | Float | Scheme AUM in crore |
| expense_ratio_pct | Float | Expense ratio percentage |
| morningstar_rating | Integer | Morningstar rating |
| risk_grade | String | Scheme risk grade |
| return_anomaly_flag | Boolean | Indicates flagged return metrics |
| expense_ratio_flag | Boolean | Indicates expense ratio outside validation range |

#### 08. Investor Transactions
| Column | Data Type | Description |
|---|---|---|
| investor_id | String | Investor identifier |
| transaction_date | Date | Transaction date |
| amfi_code | Integer | Scheme identifier |
| transaction_type | String | SIP, Lumpsum or Redemption |
| amount_inr | Float | Transaction amount in INR |
| state | String | Investor's state |
| city | String | Investor's city |
| city_tier | String | City classification |
| age_group | String | Investor age group |
| gender | String | Investor gender category |
| annual_income_lakh | Float | Annual income in lakh |
| payment_mode | String | Payment method |
| kyc_status | String | KYC verification status |

#### 09. Portfolio Holdings
| Column | Data Type | Description |
|---|---|---|
| amfi_code | Integer | Scheme identifier |
| stock_symbol | String | Stock exchange symbol |
| stock_name | String | Company name |
| sector | String | Industry sector |
| weight_pct | Float | Portfolio allocation percentage |
| market_value_cr | Float | Holding market value in crore |
| current_price_inr | Float | Current stock price in INR |
| portfolio_date | Date | Portfolio reporting date |

#### 10. Benchmark Indices
| Column | Data Type | Description |
|---|---|---|
| date | Date | Index recording date |
| index_name | String | Benchmark index name |
| close_value | Float | Closing index value |

### 3. Database Schema

#### Dimension Tables
- dim_fund: Mutual fund scheme details.
- dim_date: Calendar date information.

#### Fact Tables
- fact_nav: Daily scheme NAV records.
- fact_transactions: Investor transactions.
- fact_performance: Scheme performance metrics.
- fact_aum: Fund-house AUM records.

#### Supporting Tables
- monthly_sip_inflows
- category_inflows
- industry_folio_count
- portfolio_holdings
- benchmark_indices

### 4. Primary Keys and Foreign Keys

- dim_fund: amfi_code (Primary Key)
- dim_date: date_id (Primary Key)
- fact_nav: amfi_code + date_id (Composite Primary Key)
- fact_transactions: transaction_id (Primary Key)
- fact_performance: amfi_code (Primary Key)
- fact_aum: date_id + fund_house (Composite Primary Key)

Foreign keys:
- fact_nav.amfi_code references dim_fund.amfi_code
- fact_nav.date_id references dim_date.date_id
- fact_transactions.amfi_code references dim_fund.amfi_code
- fact_transactions.date_id references dim_date.date_id
- fact_performance.amfi_code references dim_fund.amfi_code
- fact_aum.date_id references dim_date.date_id

### 5. Data Cleaning and Validation

- Converted date columns into standard date formats.
- Sorted NAV records by scheme and date.
- Removed duplicate records.
- Validated NAV values greater than zero.
- Standardised transaction types and KYC statuses.
- Validated transaction amounts greater than zero.
- Checked performance metrics for anomalies.
- Validated expense ratios against the 0.1%–2.5% range.
- Preserved unavailable SIP growth values as NULL.

### 6. Technology Stack

- Python
- Pandas
- NumPy
- SQLAlchemy
- SQLite
- SQL
- Git and GitHub

### 7. Data Quality Summary

- Total source records: 87,533
- Cleaned datasets: 10
- Database tables: 11
- Analytical SQL queries: 10
- SQL query verification: 10/10 passed
- Foreign-key validation: Passed
