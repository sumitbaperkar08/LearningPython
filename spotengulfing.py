import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# Step 1: Download OHLC data
symbol = "BTC-USD"  # Yahoo code for Bitcoin/USD
df = yf.download(symbol, interval="1d", period="3mo")  # 3 months daily
df.dropna(inplace=True)

# Step 2: Detect Bullish and Bearish Engulfing
def detect_engulfing(df):
    signals = []
    for i in range(1, len(df)):
        prev = df.iloc[i - 1]
        curr = df.iloc[i]

        # Bullish Engulfing
        if (
            prev["Close"] < prev["Open"] and
            curr["Close"] > curr["Open"] and
            curr["Open"] < prev["Close"] and
            curr["Close"] > prev["Open"]
        ):
            signals.append("Bullish Engulfing")
        
        # Bearish Engulfing
        elif (
            prev["Close"] > prev["Open"] and
            curr["Close"] < curr["Open"] and
            curr["Open"] > prev["Close"] and
            curr["Close"] < prev["Open"]
        ):
            signals.append("Bearish Engulfing")
        else:
            signals.append("")
    signals.insert(0, "")  # align length
    df["Signal"] = signals
    return df

df = detect_engulfing(df)

# Step 3: Show detected patterns
print(df[df["Signal"] != ""])

# Step 4 (Optional): Plot
plt.figure(figsize=(12, 6))
plt.plot(df["Close"], label="Close Price")
plt.scatter(df[df["Signal"] == "Bullish Engulfing"].index, df[df["Signal"] == "Bullish Engulfing"]["Close"], color="green", marker="^", label="Bullish Engulfing")
plt.scatter(df[df["Signal"] == "Bearish Engulfing"].index, df[df["Signal"] == "Bearish Engulfing"]["Close"], color="red", marker="v", label="Bearish Engulfing")
plt.title("Engulfing Patterns on " + symbol)
plt.xlabel("Date")
plt.ylabel("Price")
plt.legend()
plt.grid()
plt.show()
