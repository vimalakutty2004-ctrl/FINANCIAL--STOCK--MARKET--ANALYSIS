
import pandas as pd
print("TCS-TATA CONSULTANCY SERVICE")

# Sample TCS Stock Market Data
data = {
    'Date': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'],
    'Open': [1500, 1520, 1510, 1530, 1540],
    'High': [1550, 1540, 1560, 1570, 1580],
    'Low': [1480, 1500, 1490, 1510, 1520],
    'Close': [1530, 1510, 1540, 1560, 1570],
    'Volume': [10000, 12000, 15000, 11000, 18000]
}

# Convert into DataFrame
df = pd.DataFrame(data)

# Display Data
print("TCS STOCK MARKET DATA")
print(df)

# Save as CSV
df.to_csv("TCS_Stock_Data.csv", index=False)

print(" Data Created Successfully!")
