
import pandas as pd


df = pd.read_csv("TCS_Cleaned_Data.csv")

print("================================")
print("       TCS COMPANY")
print("       RETURNS ANALYSIS")


# Calculate Daily Returns
df['Daily_Return'] = df['Close'].pct_change() * 100

print("\nDAILY STOCK RETURNS")
print(df[['Date', 'Close', 'Daily_Return']])

# Average Returns
print("\nAverage Daily Return:")
print(df['Daily_Return'].mean())

# Highest Return
print("\nHighest Daily Return:")
print(df['Daily_Return'].max())

# Lowest Return
print("\nLowest Daily Return:")
print(df['Daily_Return'].min())

# Save Results
df.to_csv("TCS_Returns_Analysis.csv", index=False)

print("\nRETURNS ANALYSIS COMPLETED!")
