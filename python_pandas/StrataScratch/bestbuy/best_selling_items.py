python pandas
-- StrataScratch
-- BestBuy, Amazon, eBay
-- ID 10172
-- Best Selling Item
-- Hard

sales = online_retail[(~online_retail['invoiceno'].astype(str).str.startswith('C')) & (online_retail['unitprice'] > 0)]
sales['month'] = sales['invoicedate'].dt.month
sales['total_paid'] = sales['unitprice'] * sales['quantity']
totals = sales.groupby(['month', 'description'])['total_paid'].sum().reset_index()
totals.sort_values(['month', 'total_paid'], ascending=False).drop_duplicates(subset='month')
