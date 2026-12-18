-- ============================================================
-- BLUESTOCK MUTUAL FUND ANALYTICS CAPSTONE
-- Analytical SQL Queries
-- ============================================================
-- Database: bluestock_mf.db
-- Purpose: Explore mutual fund performance, NAV, AUM,
--          SIP trends, investor behaviour and portfolio data.
-- ============================================================


-- ------------------------------------------------------------
-- QUERY 1: Top 10 Mutual Funds by Latest NAV
-- ------------------------------------------------------------

WITH latest_nav AS (
    SELECT
        amfi_code,
        date,
        nav,
        ROW_NUMBER() OVER (
            PARTITION BY amfi_code
            ORDER BY date DESC
        ) AS rn
    FROM nav_history
)
SELECT
    fm.amfi_code,
    fm.scheme_name,
    ln.date AS latest_nav_date,
    ln.nav AS latest_nav
FROM latest_nav ln
JOIN fund_master fm
    ON ln.amfi_code = fm.amfi_code
WHERE ln.rn = 1
ORDER BY ln.nav DESC
LIMIT 10;


-- ------------------------------------------------------------
-- QUERY 2: Top 10 Mutual Funds by 1-Year Returns
-- ------------------------------------------------------------

SELECT
    scheme_name,
    fund_house,
    category,
    return_1yr_pct
FROM scheme_performance
ORDER BY return_1yr_pct DESC
LIMIT 10;


-- ------------------------------------------------------------
-- QUERY 3: Top 10 Mutual Funds by Sharpe Ratio
-- ------------------------------------------------------------

SELECT
    scheme_name,
    category,
    sharpe_ratio,
    return_1yr_pct
FROM scheme_performance
WHERE sharpe_ratio IS NOT NULL
ORDER BY sharpe_ratio DESC
LIMIT 10;


-- ------------------------------------------------------------
-- QUERY 4: Latest AUM by Mutual Fund House
-- ------------------------------------------------------------

WITH latest_aum AS (
    SELECT
        fund_house,
        date,
        aum_crore,
        num_schemes,
        ROW_NUMBER() OVER (
            PARTITION BY fund_house
            ORDER BY date DESC
        ) AS rn
    FROM aum_by_fund_house
)
SELECT
    fund_house,
    date AS reporting_date,
    aum_crore,
    num_schemes
FROM latest_aum
WHERE rn = 1
ORDER BY aum_crore DESC
LIMIT 10;


-- ------------------------------------------------------------
-- QUERY 5: Top 10 Months by SIP Inflows
-- ------------------------------------------------------------

SELECT
    month,
    sip_inflow_crore,
    yoy_growth_pct
FROM monthly_sip_inflows
ORDER BY sip_inflow_crore DESC
LIMIT 10;


-- ------------------------------------------------------------
-- QUERY 6: Category-Wise Net Inflows
-- ------------------------------------------------------------

SELECT
    category,
    SUM(net_inflow_crore) AS total_net_inflow_crore,
    ROUND(AVG(net_inflow_crore), 2) AS average_monthly_inflow_crore
FROM category_inflows
GROUP BY category
ORDER BY total_net_inflow_crore DESC;


-- ------------------------------------------------------------
-- QUERY 7: Investor Analysis by Age Group
-- ------------------------------------------------------------

SELECT
    age_group,
    COUNT(*) AS total_transactions,
    COUNT(DISTINCT investor_id) AS unique_investors,
    SUM(amount_inr) AS total_transaction_value_inr,
    ROUND(AVG(amount_inr), 2) AS average_transaction_value_inr
FROM investor_transactions
GROUP BY age_group
ORDER BY total_transactions DESC;


-- ------------------------------------------------------------
-- QUERY 8: State-Wise Investor Analysis
-- ------------------------------------------------------------

SELECT
    state,
    COUNT(*) AS total_transactions,
    COUNT(DISTINCT investor_id) AS unique_investors,
    ROUND(SUM(amount_inr) / 10000000.0, 2)
        AS transaction_value_crore
FROM investor_transactions
GROUP BY state
ORDER BY transaction_value_crore DESC
LIMIT 10;


-- ------------------------------------------------------------
-- QUERY 9: Portfolio Allocation by Sector
-- ------------------------------------------------------------

SELECT
    sector,
    COUNT(DISTINCT stock_symbol) AS number_of_stocks,
    ROUND(SUM(weight_pct), 2) AS total_weight_pct,
    ROUND(AVG(weight_pct), 2) AS average_weight_pct,
    ROUND(SUM(market_value_cr), 2) AS total_market_value_cr
FROM portfolio_holdings
GROUP BY sector
ORDER BY total_market_value_cr DESC;


-- ------------------------------------------------------------
-- QUERY 10: Benchmark Index Performance
-- ------------------------------------------------------------

WITH index_values AS (
    SELECT
        index_name,
        date,
        close_value,
        ROW_NUMBER() OVER (
            PARTITION BY index_name
            ORDER BY date ASC
        ) AS first_rank,
        ROW_NUMBER() OVER (
            PARTITION BY index_name
            ORDER BY date DESC
        ) AS last_rank
    FROM benchmark_indices
),
first_values AS (
    SELECT
        index_name,
        date AS first_date,
        close_value AS first_close
    FROM index_values
    WHERE first_rank = 1
),
last_values AS (
    SELECT
        index_name,
        date AS latest_date,
        close_value AS latest_close
    FROM index_values
    WHERE last_rank = 1
)
SELECT
    f.index_name,
    f.first_date,
    f.first_close,
    l.latest_date,
    l.latest_close,
    ROUND(
        ((l.latest_close - f.first_close) / f.first_close) * 100,
        2
    ) AS percentage_change
FROM first_values f
JOIN last_values l
    ON f.index_name = l.index_name
ORDER BY percentage_change DESC;


-- ============================================================
-- END OF ANALYTICAL SQL QUERIES
-- ============================================================