
# Mutual Fund Analytics Platform
## Day 1 – Data Quality Summary

### 1. Project Overview
The project uses mutual fund datasets for analysis of fund performance, NAV history, investor transactions, AUM, and benchmark indices.

### 2. Dataset Summary

| Dataset | Rows | Columns |
|---|---:|---:|
| Fund Master | 40 | 15 |
| NAV History | 46,000 | 3 |
| AUM by Fund House | 90 | 5 |
| Monthly SIP Inflows | 48 | 6 |
| Category Inflows | 144 | 3 |
| Industry Folio Count | 21 | 6 |
| Scheme Performance | 40 | 19 |
| Investor Transactions | 32,778 | 13 |
| Portfolio Holdings | 322 | 8 |
| Benchmark Indices | 8,050 | 3 |

### 3. Data Quality Checks

- All 10 CSV datasets were successfully loaded using Pandas.
- 40 unique mutual fund schemes were identified.
- 10 unique fund houses were identified.
- No missing values were found in 9 datasets.
- Monthly SIP Inflows contained 12 missing values in the `yoy_growth_pct` column.
- Date columns are stored as strings and will require date conversion during data transformation.

### 4. AMFI Scheme Code Validation

| Validation | Result |
|---|---:|
| Fund Master Scheme Codes | 40 |
| NAV History Scheme Codes | 40 |
| Matched Codes | 40 |
| Missing Codes | 0 |
| Extra Codes | 0 |
| Duplicate Fund Master Rows | 0 |
| Duplicate NAV History Rows | 0 |

**Result:** All 40 fund master scheme codes successfully matched with NAV history.

### 5. Live NAV Data Collection

Successfully fetched live NAV data for 6 mutual fund schemes using the MFAPI service.

- HDFC Top 100 Direct
- SBI Bluechip
- ICICI Bluechip
- Nippon Large Cap
- Axis Bluechip
- Kotak Bluechip

Successfully fetched: 6/6 schemes.

### 6. Conclusion

Day 1 data ingestion, fund master exploration, live NAV collection, and AMFI scheme code validation were completed successfully.

The datasets are ready for the next stages of data cleaning, transformation, SQL integration, and exploratory data analysis.
