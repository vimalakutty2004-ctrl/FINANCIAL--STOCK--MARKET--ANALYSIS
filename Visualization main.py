
import pandas as pd
import matplotlib.pyplot as plt

# Read Cleaned Data
df = pd.read_csv("TCS_Cleaned_Data.csv")

# Graph 1 - Closing Price
plt.figure(figsize=(10, 5))

plt.plot(df['Date'], df['Close'], marker='o')

plt.title("TCS Stock Closing Price")
plt.xlabel("Date")
plt.ylabel("Closing Price")

plt.grid(True)
plt.show()


# Graph 2 - Trading Volume
plt.figure(figsize=(10, 5))

plt.bar(df['Date'], df['Volume'])

plt.title("TCS Trading Volume")
plt.xlabel("Date")
plt.ylabel("Volume")

plt.show()


# Graph 3 - High and Low Price
plt.figure(figsize=(10, 5))

plt.plot(df['Date'], df['High'], marker='o', label='High Price')
plt.plot(df['Date'], df['Low'], marker='o', label='Low Price')

plt.title("TCS High and Low Stock Price")
plt.xlabel("Date")
plt.ylabel("Price")

plt.legend()
plt.grid(True)
plt.show()

print("VISUALIZATION COMPLETED!")
