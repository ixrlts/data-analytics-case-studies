python pandas
-- StrataScratch
-- Yelp
-- ID 10048
-- Top Businesses With Most Reviews
-- Medium

yelp_business.nlargest(5, 'review_count', keep='all')[['name', 'review_count']]
