import MetaTrader5 as mt5

if not mt5.initialize():
    print("MT5 Initialize failed:", mt5.last_error())
else:
    print("MT5 Initialized")

symbol = "XAUUSDm"

# Enable the symbol
mt5.symbol_select(symbol, True)

# Get live price
tick = mt5.symbol_info_tick(symbol)
print(f"Bid: {tick.bid}, Ask: {tick.ask}")

# Get 100 1-hour candles
from datetime import datetime
import pandas as pd

rates = mt5.copy_rates_from(symbol, mt5.TIMEFRAME_H1, datetime.now(), 1000)
df = pd.DataFrame(rates)
df['time'] = pd.to_datetime(df['time'], unit='s')

print(df[['time', 'open', 'high', 'low', 'close']].tail())