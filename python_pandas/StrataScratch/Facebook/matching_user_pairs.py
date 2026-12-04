python pandas
-- StrataScratch
-- Facebook/Meta
-- ID 10085
-- Meta/Facebook Matching Users Pairs
-- Medium

merged = pd.merge(facebook_employees, facebook_employees, on=['location', 'gender'])
pairs = merged[(merged['age_x'] != merged['age_y']) & (merged['is_senior_x'] != merged['is_senior_y'])]
pairs[['id_x', 'id_y']]
