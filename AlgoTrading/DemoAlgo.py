import MetaTrader5 as mt5
import pandas as pd
from datetime import datetime
import sys

class Strategy_1:
    
    def __init__(self,symbol="XAUUSDm"):
        self.symbol = symbol
        self.df = None

    def initialize_mt5(self):
        if not mt5.initialize():
            raise RuntimeError(f"MT5 Initialization failed:{mt5.last_error()}")
        if not mt5.symbol_select(self.symbol,True):
            mt5.shutdown()
            raise RuntimeError(f"Failed to select symbol {self.symbol}")
    
    def fecth_data(self, timeframe):
        rates = pd.DataFrame(mt5.copy_rates_from_pos(self.symbol, timeframe, 0, 100))
        if rates is None:
            raise RuntimeError(f"Failed to fetch the Data. Check {self.symbol} or timeframe")
        self.df = pd.DataFrame(rates)
        self.df['time'] = pd.to_datetime(self.df['time'], unit='s')
        self.df.loc[1:, 'open'] = self.df['close'].shift(1).iloc[1:]
        self.df.drop(["tick_volume","spread","real_volume"],axis=1,inplace = True)
        return (self.df)

if __name__ == "__main__":
    strategy = Strategy_1()
    strategy.initialize_mt5()
    strategy.fecth_data(mt5.TIMEFRAME_M1)
