
import pandas as pd

# Read Cleaned Data
df = pd.read_csv("TCS_Cleaned_Data.csv")


print("       TCS COMPANY")
print("       TREND ANALYSIS")


# Compare Open and Close Price

for i in range(len(df)):

    if df['Close'].iloc[i] > df['Open'].iloc[i]:
        print(df['Date'].iloc[i], "Upward Trend")

    elif df['Close'].iloc[i] < df['Open'].iloc[i]:
        print(df['Date'].iloc[i], "Downward Trend")

    else:
        print(df['Date'].iloc[i], "No Change")


# Highest Closing Price
print("\nHighest Closing Price:")
print(df['Close'].max())

# Lowest Closing Price
print("\nLowest Closing Price:")
print(df['Close'].min())

# Average Closing Price
print("\nAverage Closing Price:")
print(df['Close'].mean())

print("\nTREND ANALYSIS COMPLETED!")
