python pandas
-- StrataScratch
-- Amazon, Dropbox
-- ID 9892
-- Second Highest Salary
-- Medium

employee['rank'] = employee['salary'].rank( method='dense', ascending=False)
second = employee[employee['rank'] == 2]
second[['salary']]
