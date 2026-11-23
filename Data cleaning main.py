
import pandas as pd

# Read Sample Stock Data
df = pd.read_csv("TCS_Stock_Data.csv")

print("ORIGINAL DATA")
print(df)

# Check Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Check Duplicate Values
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Remove Duplicate Rows
df = df.drop_duplicates()

# Remove Missing Values
df = df.dropna()

# Check Data Information
print("\nData Information:")
print(df.info())

# Save Clean Data
df.to_csv("TCS_Cleaned_Data.csv", index=False)

print("\nData Cleaning Completed Successfully!")
