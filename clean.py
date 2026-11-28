# --- Self - Reflection Questions ---

"""
1. The decision to drop values feels the most ambigious. This is because, if someone doesn't fully understand the context behind a 
piece of data, there is a risk that it'll be dropped unfairly. While the 9,999 drop was fairly obvious, I very well could've
dropped the negative values without understanding the associated context behind them. Before making that call on real data, I would
want additional info or context about the company's sale systems or how their transactions work. 

2. I think that my comments are pretty good. A lot of the decisions here feel very straightforward, and the ones that aren't get explained.

3. The way that a few data values can really affect mean, median, and sdv calculations. For example, there were 2 or 3 9,999 values
that were completely exploding the mean and median values. 

"""


import pandas as pd

print(" --- Exercise 1 --- ")
print()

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

print(" --- Exercise 2 --- ")
print()

df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())

print(" --- Exercise 3 --- ")
print()

#Check shape before cleaning
print("Shape before:", df.shape)

#Drop rows without Order ID or Order Date. Hard to identify them. 
df = df.dropna(subset = ["order_id", "order_date"])

#Fill missing QS with QS Mean. From 4800 values only 94 missing, so it would not affect the dataset too much.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean().round())

print("Shape after:", df.shape)
print(df[["order_id", "order_date", "quantity_sold"]].isnull().sum())

print(" --- Exercise 4 --- ")
print()

#Convert Order Date to a datetime, replace errors with NaT to prevent crash. 
#Attempts to fix values in other formats, then counts dates that could not be converted.
df["order_date"] = pd.to_datetime(df["order_date"], format="mixed", errors = "coerce")
print("Invalid dates:", df["order_date"].isna().sum())

#Corrects Unit Price formatting issues, removing commas and dollar signs. 
#Then converts to float. This allows this data to be used as a numerical value in the future. 
df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",","", regex=False)
    .astype(float)
    )

#Contert QS to an integer, Calculate Revenue, Print types.
df["quantity_sold"] = df["quantity_sold"].astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)

print(" --- Exercise 5 --- ")
print()

print("Duplicates: ", df.duplicated().sum())
df = df.drop_duplicates()
print("Shape after:", df.shape)

print(" --- Exercise 6 --- ")
print()

#print(df.describe().round(2)) (Made into a comment to have the actual fixed data set after)

"""
Data Quality Observations:

1. The maximum quantity sold is 9,999, which is unusually high
compared to the median of 3. This is likely a placeholder or
data-entry error, and not an actual sale.

2. The minimum unit price is -$1,774.99. Negative prices are
unusual, but could represent refunds or pricing
adjustments.

3. The minimum revenue is -$3,268. This could represent a
customer return or refund, so these values should be preserved.

"""
df = df[df["quantity_sold"] != 9999]
print(df.describe().round(2))

print("Shape after:", df.shape)

print(" --- Exercise 7 --- ")
print()

df.to_csv("data/clean_sales.csv", index=False)

df_check = pd.read_csv("data/clean_sales.csv")
print(df_check.info())

df_check = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print(df_check.info())















