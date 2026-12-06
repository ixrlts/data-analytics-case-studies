python pandas
-- StrataScratch
-- Facebook/Meta
-- ID 2007
-- Rank Variance Per Country
-- Hard

merged = pd.merge(fb_comments_count, fb_active_users, on='user_id')
merged['month'] = pd.to_datetime(merged['created_at']).dt.to_period('M').astype(str)
two_months = merged[merged['month'].isin(['2019-12', '2020-01'])]
totals = (two_months.pivot_table(index='country', columns='month', values='number_of_comments', aggfunc='sum')).rank(method='dense', ascending=False)
totals[totals['2020-01'] < totals['2019-12']].reset_index()[['country']]
