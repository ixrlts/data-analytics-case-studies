python pandas
-- StrataScratch
-- Google
-- ID 9817
-- Count Occurrences Of Words In Drafts
-- Medium

google_file_store['contents'].str.lower().str.replace(r'[^a-z\s]', '', regex=True).str.split().explode().value_counts()
