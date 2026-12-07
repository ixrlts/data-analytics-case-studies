python pandas
-- StrataScratch
-- Google
-- ID 9814
-- Counting Instances in Text
-- Hard

words = (google_file_store['contents'].str.lower().str.replace(r'[^a-z\s]', '', regex=True).str.split().explode())
words[words.isin(['bull', 'bear'])].value_counts().reset_index(name='occurrences')
