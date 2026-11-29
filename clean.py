#1. Filling is the most ambiguous, as it can be done in various ways (mean, median, mode, forward fill, backward fill, etc.) and the choice depends on the context of the data and the analysis goals.
#2. My comments are clear and concise, providing specific reasons for each data cleaning step and the implications of those steps on the dataset's integrity and analysis potential.
#3. There were several missing values in this dataset, which are now handled by dropping rows with missing critical identifiers and filling numeric gaps with the mean.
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
print("exercise 4")
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
nat_count = df["order_date"].isna().sum()
print(f"Number of NaT values in 'order_date' after conversion: {nat_count}")
df["unit_price"] = (
    df["unit_price"]
    .astype(str)
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .astype(float)
)
df["quantity_sold"] = df["quantity_sold"].round().astype(int)
df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)
print(df.dtypes)
print("exercise 5")
duplicate_count = df.duplicated().sum()
print(f"Duplicate rows found: {duplicate_count}")
if duplicate_count > 0:
    df = df.drop_duplicates().copy()
print(f"Shape after removing duplicates: {df.shape}")
print("exercise 6")
print(df.describe())
#The minimum revenue is negative, which is suspicious
#This could indicate data entry errors or returns that haven't been properly accounted for
#The maximum revenue is extremely high
#This could be due to a few high-value transactions or potential outliers that need further investigation
df = df[df["quantity_sold"] != 9999].copy()
print(f"Shape after removing placeholder quantities (9999): {df.shape}")
print("exercise 7")
import os
os.makedirs("data", exist_ok=True)
df.to_csv("data/clean_sales.csv", index=False)
df_reloaded_default = pd.read_csv("data/clean_sales.csv")
df_reloaded_default.info()
df_clean = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
df_clean.info()