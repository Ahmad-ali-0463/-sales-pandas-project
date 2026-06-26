import pandas as pd
import numpy as np
# load dataset
data = pd.read_excel("D:\summer\pandas project\sales-data.xlsx")

# Print 5 rows and columns
print(data.head())
print(data.info())

# Count rows and columns
print(data.shape)
print(data.value_counts())

# Check missing values
print(data.isnull().sum())

# check duplicates values
print("Duplicates",data.duplicated().sum())

# check columns
print(data.columns)

# Minimium price
print("Price Min",data['Price '].min())

# Maximium revenue
print("Revenue Max",data['Revenue'].max())

# Fill missing values
data['Customer'] = data["Customer"].fillna('Unknown')
print(data["Customer"])

data['Product'] = data["Product"].fillna('Unknown')
print(data["Product"])

data['Category']= data["Category"].fillna('Unknown')
print(data['Category'])

data['Revenue']= data["Revenue"].fillna(data['Revenue'].mean())
print(data["Revenue"])

data['Price ']= data['Price '].fillna(data['Price '].mean())
print(data["Price "])

data['Quantity']= data['Quantity'].fillna(data['Quantity'].mean())
print(data['Quantity'])
# Condition price Always greater than 0

df = data[data['Price ']>0]

# Revenue Always less than 999999

df = data[data['Revenue']<999999]

data['City'] = data['City '].str.lower().str.strip()
# Cleaned Data

print(f'Data Cleaned-{len(data)} orders Remaining')
print("Missing Values",df.isnull().sum().sum())

# Convert Revenue and Array
revenue = np.array(data['Revenue'])
Quantity = np.array(data['Quantity'])

# Total Revenue
print("Total Revenue",np.sum(revenue).round(2))
# Average
print("Average",np.mean(revenue).round(3))
# Max
print("Max:",int(np.max(revenue)))
# Min
print("Min:",int(np.min(revenue)))
# Total Quantity
print("Total Quantity",int(np.sum(Quantity)))

# Best prduct
print("\n Best product")
print(data.groupby('Product')['Revenue'].sum().sort_values(ascending=False).head(5))

print("\n Revenue by city")
print(data.groupby('City')['Revenue'].sum().sort_values(ascending=False))

print("\n Revenue by month")
print(data.groupby('Month')['Revenue'].sum().sort_values(ascending=False))

# Clean data saved
data.to_excel(r"D:\summer\pandas project\sales-data-clean.xlsx", index=False)
print("Cleaned data saved successfully!")