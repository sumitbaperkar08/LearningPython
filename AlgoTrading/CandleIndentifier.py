import MetaTrader5 as mt5
import pandas as pd
import csv
import os
from datetime import datetime

class CandleFetcher:
    """
    Fetches recent candlestick data from MetaTrader 5, identifies candle types,
    and saves results to a CSV file.
    """

    def __init__(self, symbol="XAUUSDm", timeframe=mt5.TIMEFRAME_H1, count=100,output_path='D:\\Work\\Programs\\Python\\LearningPython\\AlgoTrading\\Trade_Parameters.csv'):
        self.symbol = symbol
        self.timeframe = timeframe
        self.count = count
        self.output_path = output_path
        self.df = None

    def initialize_mt5(self):
        """Initializes MetaTrader 5 and selects the trading symbol."""
        if not mt5.initialize():
            raise RuntimeError(f"MT5 Initialization failed: {mt5.last_error()}")
        if not mt5.symbol_select(self.symbol, True):
            mt5.shutdown()
            raise RuntimeError(f"Failed to select symbol {self.symbol}")

    def fetch_data(self):
        """Fetches candlestick data and stores it in a DataFrame."""
        rates = mt5.copy_rates_from(self.symbol, self.timeframe, datetime.now(), self.count)
        if rates is None or len(rates) == 0:
            raise RuntimeError(f"Failed to fetch data for {self.symbol}")

        self.df = pd.DataFrame(rates)
        self.df['time'] = pd.to_datetime(self.df['time'], unit='s')

        # Optional: Uncomment this only if you want open = previous close
        self.df.loc[1:, 'open'] = self.df['close'].shift(1).iloc[1:]

    def classify_candles(self):
        """Adds a 'candle_type' column classifying each candle."""
        self.df['candle_type'] = self.df.apply(
            lambda row: 'Bullish' if row['close'] > row['open']
            else 'Bearish' if row['close'] < row['open']
            else 'Doji',
            axis=1
        )

    def save_to_csv(self):
        """Saves the candle data with type to a CSV file."""
        # Ensure the output directory exists
        os.makedirs(os.path.dirname(self.output_path), exist_ok=True)

        export_df = self.df[['time', 'open', 'high', 'low', 'close', 'candle_type']].copy()
        export_df['time'] = export_df['time'].dt.strftime('%Y-%m-%d %H:%M')

        with open(self.output_path, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(['Time', 'Open', 'High', 'Low', 'Close', 'Candle Type'])
            writer.writerows(export_df.values.tolist())

        print(f"✅ Candle data saved to: {self.output_path}")

    def print_summary(self):
        """Prints candle type and timestamp for all rows."""
        print("\n📊 Candle Summary:")
        for index, row in self.df.iterrows():
            print(f"{row['candle_type']} Candle at {row['time']} | O: {row['open']} C: {row['close']}")

    def shutdown(self):
        """Shuts down MetaTrader 5 connection."""
        mt5.shutdown()

    def run(self):
        """Runs the full data fetching and exporting process."""
        self.initialize_mt5()
        self.fetch_data()
        self.classify_candles()
        self.print_summary()
        self.save_to_csv()
        self.shutdown()


# === RUN SCRIPT ===
if __name__ == "__main__":
    fetcher = CandleFetcher()
    fetcher.run()
