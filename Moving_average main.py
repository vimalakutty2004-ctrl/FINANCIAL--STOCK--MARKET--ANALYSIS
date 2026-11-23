
import pandas as pd

# Read Cleaned Data
df = pd.read_csv("TCS_Cleaned_Data.csv")

print("================================")
print("       TCS COMPANY")
print("   MOVING AVERAGE ANALYSIS")


# Calculate 2 Days Moving Average
df['MA_2'] = df['Close'].rolling(window=2).mean()

# Calculate 3 Days Moving Average
df['MA_3'] = df['Close'].rolling(window=3).mean()

print("\nMOVING AVERAGE RESULTS")

print(df[['Date', 'Close', 'MA_2', 'MA_3']])

# Save Results
df.to_csv("TCS_Moving_Average.csv", index=False)

print("\nMOVING AVERAGE COMPLETED SUCCESSFULLY!")
