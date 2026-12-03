import pandas as pd
import matplotlib.pyplot as plt

# exercise 1: revenue by region
df = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])
print(df.groupby('region')['revenue'].sum().reset_index()) # group by region and sum revenue
print(df.head()) # top 5 rows

df['month'] = df['order_date'].dt.month # DOES NOT WORK
print(df['month'])

# 'count' counts non-blank values
by_region = df.groupby('region').agg({'revenue': 'sum', 'order_id': 'count'}).reset_index() # group by region and aggregate revenue and order count
by_region['aov'] = by_region['revenue'] / by_region['order_id'] # calculate average order value

print(by_region.sort_values('aov', ascending=False)) # print the aggregated dataframe

by_region = (df.groupby('region')['revenue'].sum().reset_index()
             .sort_values('revenue', ascending=False)) # group by region and sum revenue, then sort by revenue
print(by_region)

# plt.figure(figsize=(10,5))
# plt.bar(by_region['region'], by_region['revenue'], color='#fbbf24') # plot bar chart of revenue by region
# plt.title('Revenue by Region')
# plt.ylabel('Revenue ($)')
# plt.tight_layout()

# when doing monthly, ahave parse_date inside import statement ?
monthly = df.groupby('month')['revenue'].sum().reset_index() # group by month and sum revenue
plt.plot(monthly['month'],
         monthly['revenue']
         marker='o'
         linewidth=2,
         color='#60a5fa')
plt.title('Monthly Revenue Trend')
plt.xlabel('Month')
plt.ylabel('Revenue ($)')
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig('charts/q2_monthly_trend.png', dpi=150) # DPI is important for publication quality
plt.show()
print()

# exercise 2: monthly revenue trend

print()

# exercise 3: order size distribution

print()

# exercise 4: business question

print()

# exercise 5: seaborn version

print()

# exercise 6: multiple aggregations