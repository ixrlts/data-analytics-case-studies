sql
-- StrataScratch
-- Amazon
-- ID 10319
-- Monthly Percentage Difference
-- Hard

SELECT TO_CHAR(created_at, 'YYYY-MM') AS year_month,
ROUND (
(SUM(value) - LAG(SUM(value)) OVER (ORDER BY TO_CHAR(created_at, 'YYYY-MM')))
/ LAG(SUM(value)) OVER (ORDER BY TO_CHAR(created_at, 'YYYY-MM'))
::numeric * 100, 2
) AS revenue_diff_pct
FROM sf_transactions
GROUP BY 1
ORDER BY 1
