import pandas as pd

# --- Exercise 1 --- 

df = pd.read_csv("data/messy_sales.csv")
print(df.info())
print(df.isnull().sum())

"""
Data Qualiy Issues: 

1. 
Customer ID contains 362 missing values.
Region contains 111 missing values. 
Order ID contains 31, Order Date contains 25, Quantity sold contains 94.

2. 
Order Date should be stored as a datetime64. 
Unit price should be stored as a float64. 

3. 
Order Date has junk values such as 'TBD' that cannot be sorted. Also, formatting is inconsistent.
Unit Price is incorrectly formatted, having the $ symbol and thousands commas, as well as being stored as text.
Some values are negative, which may be refunds - context needed. 
"""

# --- Exercise 2 ---

df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())

# --- Exercise 3 ---

#Check shape before cleaning
print("Shape before:", df.shape)

#Drop rows without Order ID or Order Date. Hard to identify them. 
df = df.dropna(subset = ["order_id", "order_date"])

#Fill missing QS with QS Mean. From 4800 values only 94 missing, so 
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean().round())

print("Shape after:", df.shape)
print(df[["order_id", "order_date", "quantity_sold"]].isnull().sum())

# --- Exercise 4 --- 




