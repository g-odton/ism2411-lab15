import pandas as pd
import matplotlib.pyplot as plt

# exercise 1: revenue by region ====================================
df = pd.read_csv('data/clean_sales.csv', parse_dates=['order_date'])
by_region = df.groupby("region")["revenue"].sum().reset_index()
by_region = by_region.sort_values("revenue", ascending=False)
print(by_region) 

plt.figure(figsize=(10,5))
plt.bar(by_region['region'], by_region['revenue'], color='#fbbf24') # plot bar chart of revenue by region
plt.title('Revenue by Region')
plt.ylabel('Revenue ($)')
plt.tight_layout()
plt.savefig('charts/q1_revenue_by_region.png', dpi=150) # DPI is important for publication quality
plt.close()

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
plt.close()

# exercise 3: order size distribution ====================================
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="#34d399", edgecolor="black", alpha=0.8)
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Number of Orders")
plt.savefig("charts/q3_order_distribution.png", dpi=150)
print(f"Median order: ${df['revenue'].median():,.2f}")
print(f"Mean order:   ${df['revenue'].mean():,.2f}")
plt.close()
# the distribution is skewed to the right, with a long tail of high-value orders. the median is lower than the mean, indicating that most orders are smaller than the average. for a business analyst, this suggests that while there are some high-value orders, the majority of orders are relatively small. this insight can inform marketing strategies, pricing models, and inventory management to better cater to the typical customer.

# exercise 4: business question ====================================
df = df.drop_duplicates()
df['revenue'] = df['revenue'].fillna(df['revenue'].mean())
product_revenue = df.groupby('product_category')['revenue'].sum().reset_index()
top_product = product_revenue.loc[product_revenue['revenue'].idxmax()]
product_revenue = product_revenue.sort_values('revenue', ascending=False)
plt.figure(figsize=(10,6))
plt.bar(product_revenue['product_category'].head(10), product_revenue['revenue'].head(10))
plt.xlabel('Product Type')
plt.ylabel('Total Revenue ($)')
plt.title('Top 10 Products by Revenue')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.close()
# business question: which product category produces the most revenue?
# chose bar graph because it'd be easier to categorize revenue based on product type with a bar chart instead of a line chart or something else

# exercise 5: seaborn version ====================================
import seaborn as sns
sns.set_theme(style="darkgrid")
sns.histplot(df["revenue"], bins=20, kde=True)
plt.title("Order Size Distribution")
plt.xlabel("Revenue ($)")
plt.ylabel("Number of Orders")
plt.savefig("charts/q3_seaborn_order_distribution.png", dpi=150)
plt.close()
# significantly less code required, easier to parse due to back-grid, possibly added info somehow? because the line is much higher than the bars, but maybe sns considers different information too

# exercise 6: multiple aggregations ====================================
# 'count' counts non-blank values
by_region = df.groupby('region').agg({'revenue': 'sum', 'order_id': 'count'}).reset_index() # group by region and aggregate revenue and order count
by_region['aov'] = by_region['revenue'] / by_region['order_id'] # calculate average order value

print(by_region.sort_values('aov', ascending=False)) # print the aggregated dataframe

by_region = (df.groupby('region')['revenue'].sum().reset_index()
             .sort_values('revenue', ascending=False)) # group by region and sum revenue, then sort by revenue
print(by_region)
# the region with most orders would be the south, and the one with the highest average order value would be the north.

# self-assessment questions ====================================
# 1. if someone looked at my charts, they could probably state the key findings.
# 2. q1: The South region drove $605,454.95 in revenue, which is 129% above the average (470758.9825?).
# 2. q2: December / the 12th month drove $200,000 in revenue.
# 2. q3: The majority of orders brought little to no revenue since the graph is left-skewed (?)
# 3. aggregation feels unclear, but only because there's a single exercise on it. 