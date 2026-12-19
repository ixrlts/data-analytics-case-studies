python pandas
-- StrataScratch
-- Google
-- ID 9813
-- Make the friends network symmetric
-- Medium

part1 = google_friends_network[['user_id', 'friend_id']]
part2 = google_friends_network[['user_id', 'friend_id']].rename(
    columns={'user_id': 'friend_id', 'friend_id': 'user_id'})
result = pd.concat([part1, part2]).drop_duplicates().reset_index(drop=True)
