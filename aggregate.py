import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# exercise 1: revenue by region ====================================
df = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])
region_revenue = df.groupby('region')['revenue'].sum().reset_index() # group by region and sum revenue
print(region_revenue) 

plt.figure(figsize=(10,5))
plt.bar(by_region['region'], by_region['revenue'], color='#fbbf24') # plot bar chart of revenue by region
plt.title('Revenue by Region')
plt.ylabel('Revenue ($)')
plt.tight_layout()
plt.savefig('charts/q1_revenue_by_region.png', dpi=150) # DPI is important for publication quality
plt.show()

# exercise 2: monthly revenue trend ====================================
df['month'] = df['order_date'].dt.month # DOES NOT WORK ?
print(df['month'])

# when doing monthly, have parse_date inside import statement ?
monthly = df.groupby('month')['revenue'].sum().reset_index() # group by month and sum revenue
plt.plot(monthly['month'],
         monthly['revenue'],
         marker='o',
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
print()

# 'count' counts non-blank values
by_region = df.groupby('region').agg({'revenue': 'sum', 'order_id': 'count'}).reset_index() # group by region and aggregate revenue and order count
by_region['aov'] = by_region['revenue'] / by_region['order_id'] # calculate average order value

print(by_region.sort_values('aov', ascending=False)) # print the aggregated dataframe

by_region = (df.groupby('region')['revenue'].sum().reset_index()
             .sort_values('revenue', ascending=False)) # group by region and sum revenue, then sort by revenue
print(by_region)


# exercise 3: order size distribution ====================================
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="#34d399", edgecolor="black", alpha=0.8)
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Number of Orders")
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()
print(f"Median order: ${df['revenue'].median():,.2f}")
print(f"Mean order:   ${df['revenue'].mean():,.2f}")
# the distribution is 

# exercise 4: business question ====================================

print()

# exercise 5: seaborn version ====================================

print()

# exercise 6: multiple aggregations ====================================