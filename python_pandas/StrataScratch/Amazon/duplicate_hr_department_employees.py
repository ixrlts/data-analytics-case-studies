python pandas
-- StrataScratch
-- Amazon
-- ID 9858
-- Duplicate HR Department Employees
-- Medium

hr = worker[worker['department'] == 'HR'][['first_name', 'department']]
pd.concat([hr, hr])
