import pandas as pd
import matplotlib.pyplot as plt

# exercise 1: revenue by region
df = pd.read_csv('data/clean_sales.csv')
print(df.groupby('region')['revenue'].sum().reset_index())
print(df.head())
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