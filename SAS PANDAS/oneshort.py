# -------------------------------
# 🐼 PANDAS ONE-SHOT PRACTICE FILE
# -------------------------------

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# SERIES
# -------------------------------
my_list = [12, 32, 34, 45, 56]
arr = pd.array([23, 45, 56, 67, 78])
d = {'1': 12, '2': 34, '3': 45}

print(pd.Series(my_list))
print(pd.Series(arr))
print(pd.Series(d))

# -------------------------------
# DATAFRAME CREATION
# -------------------------------
data = {'name': ['abc', 'def', 'ghi'],
        'age': [23, 34, 45],
        'salary': [23000, 34000, 45000]}

df = pd.DataFrame(data)
print(df)

data_list = [['abc', 23, 2300],
             ['def', 34, 3400],
             ['ghi', 45, 4500]]

col = ['nameeeeeeeee', 'ageeeeeeee', 'salaryyy']
df1 = pd.DataFrame(data_list, columns=col)
print(df1)

# Accessing column
print(df1['salaryyy'])

# Creating new column
df1['bonus'] = df1['salaryyy'] * 2
print(df1)

# -------------------------------
# COMMON PANDAS OPERATIONS
# -------------------------------
df2 = pd.DataFrame({'Name': ['A', 'B'], 'Age': [25, 30]})
s = pd.Series([10, 20, 30])

print(df2)
print(s)

# View Data
df2.head()
df2.tail(3)
df2.shape
df2.info()
df2.describe()
df2.columns
df2.dtypes

# Select Data
df2['Name']
df2[['Name', 'Age']]
df2.iloc[0]
df2.iloc[0:3]
df2.loc[0, 'Name']
df2.loc[df2['Age'] > 25]

# Modify Data
df2['Salary'] = [50000, 60000]
df2.rename(columns={'Name': 'FullName'}, inplace=True)
df2.drop('Salary', axis=1, inplace=True)
df2.drop(0, axis=0, inplace=True)

# Handle Missing Data
df2.isnull().sum()
df2.dropna(inplace=True)
df2.fillna(0, inplace=True)
df2['Age'].fillna(df2['Age'].mean(), inplace=True)

# Sorting & Filtering
df2.sort_values('Age', ascending=True)
df2[df2['Age'] > 25]
df2[(df2['Age'] > 20) & (df2['Age'] < 30)]

# Grouping & Aggregation (using df1 for example)
df1.groupby('ageeeeeeee')['salaryyy'].mean()
df1.groupby('ageeeeeeee').agg({'salaryyy': ['mean', 'max', 'min']})

# Merge, Join & Concat
df_a = pd.DataFrame({'id': [1, 2], 'Name': ['A', 'B']})
df_b = pd.DataFrame({'id': [1, 2], 'Salary': [50000, 60000]})
pd.merge(df_a, df_b, on='id')

df_a.join(df_b.set_index('id'), on='id')
pd.concat([df_a, df_b], axis=0)

# Apply & Lambda
df_b['Bonus'] = df_b['Salary'].apply(lambda x: x * 0.1)

# Indexing
df_b.set_index('id', inplace=True)
df_b.reset_index(inplace=True)

# Date/Time Handling
df_b['Date'] = pd.to_datetime(['2025-01-01', '2025-01-02'])
df_b['Year'] = df_b['Date'].dt.year
df_b['Month'] = df_b['Date'].dt.month

# Visualization (works in Jupyter/IDE)
df_b['Salary'].plot(kind='hist')
df_b.plot(x='id', y='Salary', kind='bar')

# Export Data
df_b.to_csv('output.csv', index=False)
df_b.to_excel('output.xlsx', index=False)

# Useful Tricks
df_b.sort_index()
df_b.sample(5)
df_b.nunique()
df_b.corr()
df_b.duplicated().sum()
df_b.drop_duplicates(inplace=True)

print(df_b)




