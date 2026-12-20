python pandas
-- StrataScratch
-- Google, Microsoft, Oracle
-- ID 2170
-- Department Workforce Analysis
-- Medium

expanded = techcorp_workforce[techcorp_workforce['joining_date'] > '2020-12-31']
dept = expanded.groupby('department').agg(
    headcount=('id', 'size'),
    total_payroll=('salary', 'sum'),
    avg_salary=('salary', 'mean')
).reset_index()
dept = dept[dept['headcount'] >= 5]
dept
