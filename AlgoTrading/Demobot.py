import MetaTrader5 as mt5
import pandas as pd
import math
from datetime import datetime

# Initialize MetaTrader 5
if not mt5.initialize():
    print("MT5 Initialization failed:", mt5.last_error())
    quit()
# Fetch last 100 candles (H1)
symbol = "XAUUSDm"  
if not mt5.symbol_select(symbol, True):
    print(f"Failed to select symbol {symbol}")
    mt5.shutdown()
    quit()

rates = mt5.copy_rates_from(symbol, mt5.TIMEFRAME_H1, datetime.now(), 100)
df = pd.DataFrame(rates)
df['time'] = pd.to_datetime(df['time'], unit='s')

# # Fetch last 10 candles of 1D,4H,1H & 1M
# rates_1d = mt5.copy_rates_from(self.df['symbol'][0], mt5.TIMEFRAME_D1, datetime.now(), 10)
# rates_4h = mt5.copy_rates_from(self.df['symbol'][0], mt5.TIMEFRAME_H4, datetime.now(), 10)
# rates_1h = mt5.copy_rates_from(self.df['symbol'][0], mt5.TIMEFRAME_H1, datetime.now(), 10)
# rates_1m = mt5.copy_rates_from(self.df['symbol'][0], mt5.TIMEFRAME_M1, datetime.now(), 10)
# df_1d = pd.DataFrame(rates_1d)
# df_4h = pd.DataFrame(rates_4h)
# df_1h = pd.DataFrame(rates_1h)
# df_1m = pd.DataFrame(rates_1m)
# df_1d['time'] = pd.to_datetime(df_1d['time'], unit='s')
# df_4h['time'] = pd.to_datetime(df_4h['time'], unit='s')
# df_1h['time'] = pd.to_datetime(df_1h['time'], unit='s')
# df_1m['time'] = pd.to_datetime(df_1m['time'], unit='s')

with open ('D:\Work\Programs\Python\LearningPython\AlgoTrading\Trade_Parameters.txt', 'w') as file:
    file.write(f"Symbol: {symbol}\n")
    file.write(df.to_string(index=False))  # Save DataFrame to file without index
    print(df)
# Class for Calculation's
# class Trade_Calculater:
#     def __init__(self, entry_price, stop_loss, account_balance):
#         self.entry_price = entry_price   # Entry price of the trade
#         self.stop_loss = stop_loss  # Stop loss price
#         self.account_balance = account_balance # Total account balance

#     def SL_pip(self): # Calculate the stop loss in pips
#         return abs(self.entry_price - self.stop_loss)

#     def lots(self, symbol):# Return the lot size based on the symbol
#         if symbol == 'XAUUSDm':
#             return self.cal_xauusd_lots()
#         elif symbol == 'USDJPYm':
#             return self.cal_usdjpy_lots()

#     def cal_xauusd_lots(self):# Calculate lot size for XAUUSD
#         risk_per_trade = self.account_balance * 0.1 # 10% risk per trade
#         lot_size = risk_per_trade / self.SL_pip()
#         return math.floor(lot_size)/100

#     def cal_usdjpy_lots(self):# Calculate lot size for USDJPY
#         risk_per_trade = self.account_balance * 0.1 # 10% risk per trade
#         lot_size = risk_per_trade / 0.68 / self.SL_pip()
#         return math.floor(lot_size)



