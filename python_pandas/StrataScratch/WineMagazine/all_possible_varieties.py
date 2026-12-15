python pandas
-- StrataScratch
-- Wine Magazine
-- ID 10025
-- Find all possible varieties which occur in either of the winemag datasets
-- Medium

varieties = pd.concat([winemag_p1['variety'], winemag_p2['variety']]).drop_duplicates().dropna()
varieties.sort_values().reset_index(drop=True).to_frame().reset_index()
