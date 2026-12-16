python pandas
-- StrataScratch
-- Amazon
-- ID 10319
-- Monthly Percentage Difference
-- Hard

sf_transactions['year_month'] = pd.to_datetime(sf_transactions['created_at']).dt.strftime('%Y-%m')
monthly = (sf_transactions.groupby('year_month')['value'].sum().sort_index().pct_change() * 100).round(2).reset_index(name='revenue_diff_pct')
monthly[['year_month', 'revenue_diff_pct']]
