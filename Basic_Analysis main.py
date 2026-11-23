print("TCS STOCK MARKET ANALYSIS")

import pandas as pd

# Read Cleaned Data
df = pd.read_csv("TCS_Cleaned_Data.csv")

print("BASIC FINANCIAL ANALYSIS")

# Maximum Stock Price
print("\nMaximum Stock Price:")
print(df['High'].max())

# Minimum Stock Price
print("\nMinimum Stock Price:")
print(df['Low'].min())

# Average Closing Price
print("\nAverage Closing Price:")
print(df['Close'].mean())

# Total Trading Volume
print("\nTotal Trading Volume:")
print(df['Volume'].sum())

# Highest Closing Price
print("\nHighest Closing Price:")
print(df['Close'].max())

# Lowest Closing Price
print("\nLowest Closing Price:")
print(df['Close'].min())
