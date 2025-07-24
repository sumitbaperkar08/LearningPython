# pandas_functions_explained.py
"""
This file explains the most important functions and methods in the Pandas library
with simple examples and comments.
"""

import pandas as pd

# 1. Creating DataFrame from a dictionary
data = {
    'Name': ['Alice', 'Bob', 'Charlie'],
    'Age': [25, 30, 35],
    'City': ['Delhi', 'Mumbai', 'Pune']
}
df = pd.DataFrame(data)
print("\nDataFrame:")
print(df)

# 2. Viewing Data
print("\nHead:")
print(df.head())
print("\nTail:")
print(df.tail(2))
print("\nShape:", df.shape)
print("\nColumns:", df.columns)
print("\nIndex:", df.index)
print("\nInfo:")
df.info()
print("\nDescribe:")
print(df.describe())

# 3. Selecting Data
print("\nSingle Column:")
print(df['Name'])
print("\nMultiple Columns:")
print(df[['Name', 'Age']])
print("\nRow by Label:")
print(df.loc[0])
print("\nRow by Position:")
print(df.iloc[1])
print("\nFilter rows where Age > 28:")
print(df[df['Age'] > 28])

# 4. Modifying Data
print("\nAdd Salary column:")
df['Salary'] = [50000, 60000, 55000]
print(df)
print("\nModify Alice's Age to 26:")
df.loc[0, 'Age'] = 26
print(df)
print("\nRename column 'Name' to 'FullName':")
df.rename(columns={'Name': 'FullName'}, inplace=True)
print(df)
print("\nDrop Salary column:")
df.drop('Salary', axis=1, inplace=True)
print(df)
print("\nDrop second row:")
df.drop(1, axis=0, inplace=True)
print(df)

# 5. Handling Missing Data
print("\nHandling missing values:")
df.loc[3] = [None, None, None]  # add a row with missing values
print(df)
print("\nCheck for null values:")
print(df.isnull())
print("\nFill missing values with 0:")
print(df.fillna(0))
print("\nDrop rows with any missing value:")
print(df.dropna())

# 6. Operations
print("\nAge + 5:")
print(df['Age'] + 5)
print("\nAverage Age:", df['Age'].mean())
print("\nMax Age:", df['Age'].max())
print("\nSum of Ages:", df['Age'].sum())

# 7. Grouping & Aggregation
print("\nGroup by City and average Age:")
print(df.groupby('City')['Age'].mean())

# 8. Sorting
print("\nSort by Age:")
print(df.sort_values(by='Age'))

# 9. Merging DataFrames
df1 = pd.DataFrame({'ID': [1, 2], 'Name': ['A', 'B']})
df2 = pd.DataFrame({'ID': [1, 2], 'Score': [90, 80]})
merged = pd.merge(df1, df2, on='ID')
print("\nMerged DataFrame:")
print(merged)

# 10. Concatenating
print("\nConcatenate vertically:")
print(pd.concat([df1, df2], axis=0))

# 11. File IO (commented out, for demo only)
# df.to_csv("output.csv", index=False)
# df = pd.read_csv("output.csv")

# 12. Date Handling
dates = pd.date_range(start='2023-01-01', periods=3)
df['Date'] = dates
print("\nDataFrame with dates:")
print(df)
print("\nYear:", df['Date'].dt.year)
print("Month:", df['Date'].dt.month)

# 13. Apply custom function
df['AgePlusOne'] = df['Age'].apply(lambda x: x + 1 if pd.notnull(x) else x)
print("\nAge + 1 using apply:")
print(df)

# 14. Index Management
df.set_index('FullName', inplace=True)
print("\nSet index to FullName:")
print(df)
df.reset_index(inplace=True)
print("\nReset index:")
print(df)