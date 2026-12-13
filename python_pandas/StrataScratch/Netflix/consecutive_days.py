python pandas
-- StrataScratch
-- Netflix, Salesforce
-- ID 2054
-- Consecutive Days
-- Hard

sf_events['record_date'] = pd.to_datetime(sf_events['record_date'])
days = sf_events[['user_id', 'record_date']].drop_duplicates().sort_values(['user_id', 'record_date'])
days['date_2_ahead'] = days.groupby('user_id')['record_date'].shift(-2)
streaks = days[days['date_2_ahead'] - days['record_date'] == pd.Timedelta(days=2)]
streaks[['user_id']].drop_duplicates()
