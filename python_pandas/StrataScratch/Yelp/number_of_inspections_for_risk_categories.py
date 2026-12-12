python pandas
-- StrataScratch
-- Yelp
-- ID 10130
-- Find the number of inspections for each risk category by inspection type
-- Medium

df = sf_restaurant_health_violations 
df['scores'] = df['risk_category'].map({'High Risk': 3, 'Moderate Risk': 2, 'Low Risk': 1}).fillna(0)
inspections = df.groupby(['inspection_id', 'inspection_type'])['scores'].max().reset_index()
risks = pd.crosstab(index=inspections['inspection_type'], columns=inspections['scores']).rename(columns={0.0: 'no_risk_results', 1.0: 'low_risk_results', 2.0: 'medium_risk_results', 3.0: 'high_risk_results'})
risks['total_inspections'] = risks.sum(axis=1)
risks = risks.sort_values('total_inspections', ascending=False).reset_index()
risks
