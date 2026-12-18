python pandas
-- StrataScratch
-- Amazon, Google
-- ID 2102
-- Flags per Video
-- Medium

user_flags = user_flags.dropna(subset=['flag_id']).drop_duplicates(subset=['video_id', 'user_firstname', 'user_lastname'])
user_flags = user_flags.groupby('video_id').size().reset_index(name='num_unique_users')
