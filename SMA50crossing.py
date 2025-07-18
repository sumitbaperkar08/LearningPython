import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# 1. Fetch historical data
symbol = 'AAPL'  # You can use 'BTC-USD' for Bitcoin, 'RELIANCE.NS' for Indian stocks
data = yf.download(symbol, start='2022-01-01', end='2023-12-31')

# 2. Calculate moving averages
data['SMA50'] = data['Close'].rolling(window=50).mean()
data['SMA200'] = data['Close'].rolling(window=200).mean()

# 3. Generate Buy/Sell signals
data['Signal'] = 0
data['Signal'][50:] = data['SMA50'][50:] > data['SMA200'][50:]
data['Position'] = data['Signal'].diff()

# 4. Plot the results
plt.figure(figsize=(14, 7))
plt.plot(data['Close'], label='Close Price', alpha=0.5)
plt.plot(data['SMA50'], label='SMA50', color='blue')
plt.plot(data['SMA200'], label='SMA200', color='red')

# Mark Buy and Sell
plt.plot(data[data['Position'] == 1].index, data['SMA50'][data['Position'] == 1], '^', color='green', label='Buy Signal', markersize=10)
plt.plot(data[data['Position'] == -1].index, data['SMA50'][data['Position'] == -1], 'v', color='red', label='Sell Signal', markersize=10)

plt.title(f"{symbol} - Moving Average Crossover Strategy")
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.grid()
plt.show()
