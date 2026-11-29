#1. 
#2. 
#3. 
import pandas as pd
print("exercise 1")
df = pd.read_csv("data/messy_sales.csv")
df.info()
print(df.isnull().sum())
#Customer ID is missing 362 values
#Order Date is a string and needs to be converted to a datetime object
#Unit Price is a string and needs to be converted to a float
print("exercise 2")
df.columns = df.columns.str.lower().str.replace(" ", "_", regex=False)
print(df.columns.tolist())
print("exercise 3")
print(f"Shape before handling missing values: {df.shape}")
df = df.dropna(subset=["order_id", "order_date"]).copy()
numeric_cols = df.select_dtypes(include=["number"]).columns
for col in numeric_cols:
    if df[col].isnull().sum() > 0:
        df[col] = df[col].fillna(df[col].mean())
print(f"Shape after handling missing values: {df.shape}")
#Without a unique order ID, we cannot accurately analyze the data, so we drop rows with missing order IDs
#Filling small gaps in numeric columns with the mean is a common practice to maintain the dataset's integrity while minimizing skew
