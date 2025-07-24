# metatrader5_functions_explained.py
"""
This file explains the main functions and methods available in the MetaTrader5 (MT5) Python library.
Make sure MetaTrader 5 terminal is installed and logged in.
"""

import MetaTrader5 as mt5
from datetime import datetime
import pandas as pd

# Initialize MT5
if not mt5.initialize():
    print("Initialize() failed, error code:", mt5.last_error())
    quit()

print("\nMT5 initialized successfully.")

# ---------------------------
# 1. Terminal and Account Info
# ---------------------------
print("\nTerminal Info:")
print(mt5.terminal_info())

print("\nAccount Info:")
print(mt5.account_info())

# ---------------------------
# 2. Symbol Functions
# ---------------------------
symbol = "XAUUSDm"

print("\nSelect Symbol:")
print(mt5.symbol_select(symbol, True))

print("\nSymbol Info:")
print(mt5.symbol_info(symbol))

print("\nSymbol Info Tick:")
print(mt5.symbol_info_tick(symbol))

# ---------------------------
# 3. Market Data Retrieval
# ---------------------------
print("\nGet Ticks (last 10 minutes):")
ticks = mt5.copy_ticks_from(symbol, datetime.now(), 1000, mt5.COPY_TICKS_ALL)
print(ticks[:5])

print("\nGet Rates from datetime:")
rates = mt5.copy_rates_from(symbol, mt5.TIMEFRAME_M1, datetime(2024, 1, 1), 10)
print(pd.DataFrame(rates))

print("\nGet Rates Range:")
rates_range = mt5.copy_rates_range(symbol, mt5.TIMEFRAME_H1, datetime(2024, 6, 1), datetime(2024, 6, 2))
print(pd.DataFrame(rates_range))

# ---------------------------
# 4. Orders and Positions
# ---------------------------
print("\nOpen Orders:")
print(mt5.orders_get())

print("\nOpen Positions:")
print(mt5.positions_get())

print("\nPosition by Symbol:")
print(mt5.positions_get(symbol=symbol))

# ---------------------------
# 5. Sending Orders (DEMO only)
# ---------------------------
order = {
    "action": mt5.TRADE_ACTION_DEAL,
    "symbol": symbol,
    "volume": 0.01,
    "type": mt5.ORDER_TYPE_BUY,
    "price": mt5.symbol_info_tick(symbol).ask,
    "sl": 0,
    "tp": 0,
    "deviation": 10,
    "magic": 234000,
    "comment": "test order",
    "type_time": mt5.ORDER_TIME_GTC,
    "type_filling": mt5.ORDER_FILLING_IOC,
}

# Uncomment to send order (Demo only)
# result = mt5.order_send(order)
# print("\nOrder Result:")
# print(result)

# ---------------------------
# 6. Order History
# ---------------------------
print("\nOrder History:")
history = mt5.history_deals_get(datetime(2024, 6, 1), datetime.now())
print(history[:5])

# ---------------------------
# 7. Shutdown MT5 Connection
# ---------------------------
mt5.shutdown()
print("\nMT5 shut down.")
