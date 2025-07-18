import finnhub
import pandas as pd
import time

# Your API key from dashboard
api_key = "d1rneg1r01qk8n6836d0d1rneg1r01qk8n6836dg"  # 🔁 Replace this

# Setup client
client = finnhub.Client(api_key=api_key)

# Example: Get daily candles for AAPL from Jan 1 to July 1, 2025
symbol = "AAPL"
resolution = "D"  # D = Daily
from_unix = int(time.mktime(time.strptime('2025-01-01', '%Y-%m-%d')))
to_unix = int(time.mktime(time.strptime('2025-07-01', '%Y-%m-%d')))

# Fetch candles
candles = client.stock_candles(symbol, resolution, from_unix, to_unix)

# Convert to DataFrame
df = pd.DataFrame(candles)
df['t'] = pd.to_datetime(df['t'], unit='s')  # Convert timestamp
df = df.rename(columns={"c": "Close", "h": "High", "l": "Low", "o": "Open", "v": "Volume", "t": "Date"})
df = df[["Date", "Open", "High", "Low", "Close", "Volume"]]

print(df.head())
