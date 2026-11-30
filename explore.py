# Reflection
# 1. A boolean filter kepps rows that meet a conditio  and removes rows that don't.
# 2. df["revenue"] returns a series, and df[["revenue"]] returns a DataFrame with one column. This distinction matters when a function needs a type of data structure. 
# 3. If I were explaining to a colleague why I chose pandas for this task, I would say because it lets me automate repetitive tasks that you have to manually do in Excel.

import pandas as pd

# Exercise 1
df = pd.read_csv("data/retail_sales.csv")
print(df.head())
print(df.shape)
print(df.columns.tolist())
print(df.dtypes)

# Exercise 2
south = df[df['region'] == 'South']
print(len(south))
print(south.head())

# Exercise 3
top5 = df.sort_values('revenue', ascending=False).head(5)
print(top5)

# Exercise 4
big_south = df[(df['region'] == 'South') & (df['revenue'] > 1000)]
print(len(big_south))
print(big_south.head())

# Exercise 5
df['per_unit'] = df['revenue'] / df['quantity']
print(df.head())
print(df['per_unit'].mean())

# Exercise 6
print(df['region'].unique())
print(df['region'].value_counts())

# Exercise 7
subset = df[['region', 'product', 'revenue']]
print(subset.shape)

# Exercise 8
df.to_csv('data/explored.csv', index=False)