
-- 1. Top 5 mutual funds by AUM
SELECT
    f.scheme_name,
    f.fund_house,
    p.aum_crore
FROM dim_fund f
JOIN fact_performance p ON f.amfi_code = p.amfi_code
ORDER BY p.aum_crore DESC
LIMIT 5;


-- 2. Average NAV per month
SELECT
    d.year,
    d.month,
    ROUND(AVG(n.nav), 2) AS average_nav
FROM fact_nav n
JOIN dim_date d ON n.date_id = d.date_id
GROUP BY d.year, d.month
ORDER BY d.year, d.month;


-- 3. SIP inflow year-on-year growth
SELECT
    month,
    sip_inflow_crore,
    yoy_growth_pct
FROM monthly_sip_inflows
ORDER BY month;


-- 4. Total transactions by state
SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_transactions DESC;


-- 5. Funds with expense ratio below 1%
SELECT
    scheme_name,
    fund_house,
    expense_ratio_pct
FROM dim_fund
WHERE expense_ratio_pct < 1.0
ORDER BY expense_ratio_pct;


-- 6. Total AUM by fund house
SELECT
    fund_house,
    ROUND(SUM(aum_crore), 2) AS total_aum_crore
FROM fact_aum
GROUP BY fund_house
ORDER BY total_aum_crore DESC;


-- 7. Transactions by transaction type
SELECT
    transaction_type,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount_inr), 2) AS total_amount
FROM fact_transactions
GROUP BY transaction_type
ORDER BY total_amount DESC;


-- 8. Category-wise net inflows
SELECT
    category,
    ROUND(SUM(net_inflow_crore), 2) AS total_net_inflow
FROM category_inflows
GROUP BY category
ORDER BY total_net_inflow DESC;


-- 9. Industry folio growth trend
SELECT
    month,
    total_folios_crore,
    equity_folios_crore,
    debt_folios_crore
FROM industry_folio_count
ORDER BY month;


-- 10. Top 10 portfolio holdings by market value
SELECT
    stock_name,
    sector,
    ROUND(SUM(market_value_cr), 2) AS total_market_value
FROM portfolio_holdings
GROUP BY stock_name, sector
ORDER BY total_market_value DESC
LIMIT 10;
