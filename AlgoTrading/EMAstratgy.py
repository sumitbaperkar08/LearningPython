import MetaTrader5 as mt5
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
import sys

class BacktestStrategy:
    """
    A backtesting engine for a dual-timeframe trading strategy using MetaTrader5.

    Strategy Logic:
    - Uses 1-hour (H1) candles to identify bullish or bearish engulfing patterns.
    - Upon confirmation, checks the 1-minute (M1) timeframe for EMA 9/15 crossover for entry.
    - Applies a stop loss just below/above EMA depending on direction, with a take profit set at 1:2 risk-reward.
    - Tracks trades, balance, equity curve, and computes basic performance metrics.
    """
    def __init__(self, symbol="XAUUSDm", start_date=datetime(2000, 1, 1), end_date=datetime.now(), initial_balance=100, risk_per_trade=0.01, slippage=0.1):
        self.symbol = symbol
        self.start_date = start_date
        self.end_date = end_date
        self.initial_balance = initial_balance
        self.balance = initial_balance
        self.risk_per_trade = risk_per_trade
        self.slippage = slippage
        self.equity_curve = []
        self.trades = []

        if not mt5.initialize():
            print("MT5 initialization failed:", mt5.last_error())
            sys.exit()

    # This method retrieves historical price data from MetaTrader5 based on the timeframe and date range or bar count
    def fetch_data(self, timeframe, from_date, to_date=None, bars=None):
        if bars:
            return pd.DataFrame(mt5.copy_rates_from(self.symbol, timeframe, from_date, bars))
        elif to_date:
            return pd.DataFrame(mt5.copy_rates_range(self.symbol, timeframe, from_date, to_date))
        return pd.DataFrame()

    # Checks for a bullish engulfing pattern: current candle engulfs the previous red candle
    def is_bullish_engulfing(self, prev, curr):
        return prev['close'] < prev['open'] and curr['close'] > curr['open'] and curr['close'] > prev['open']
    def is_bearish_engulfing(self, prev, curr):
        return prev['close'] > prev['open'] and curr['close'] < curr['open'] and curr['close'] < prev['open']

    # Executes the backtest by looping through 1H candles, confirming engulfing pattern, checking M1 EMA crossover, and managing trade execution
    def run(self):
        df_1h = self.fetch_data(mt5.TIMEFRAME_H1, self.start_date, self.end_date)
        if df_1h.empty:
            print("No data fetched for 1H timeframe.")
            mt5.shutdown()
            sys.exit()

        df_1h['time'] = pd.to_datetime(df_1h['time'], unit='s')

        for i in range(1, len(df_1h)):
            prev, curr = df_1h.iloc[i - 1], df_1h.iloc[i]
            direction = None

            if self.is_bullish_engulfing(prev, curr):
                direction = "buy"
            elif self.is_bearish_engulfing(prev, curr):
                direction = "sell"

            if direction:
                df_1m = self.fetch_data(mt5.TIMEFRAME_M1, curr['time'], bars=1000)
                if df_1m.empty:
                    continue

                df_1m['time'] = pd.to_datetime(df_1m['time'], unit='s')
                df_1m['ema9'] = df_1m['close'].ewm(span=9).mean()
                df_1m['ema15'] = df_1m['close'].ewm(span=15).mean()

                trade_opened = False
                entry_price = sl = tp = None
                entry_time = exit_time = result = None

                for j in range(1, len(df_1m)):
                    row_prev, row = df_1m.iloc[j - 1], df_1m.iloc[j]

                    if direction == "buy" and row_prev['ema9'] < row_prev['ema15'] and row['ema9'] > row['ema15']:
                        entry_price = row['close'] + self.slippage
                        sl = min(row['ema9'], row['ema15'])
                        risk = entry_price - sl
                        if risk <= 0: break
                        tp = entry_price + 2 * risk
                        entry_time = row['time']
                        trade_opened = True
                        break

                    elif direction == "sell" and row_prev['ema9'] > row_prev['ema15'] and row['ema9'] < row['ema15']:
                        entry_price = row['close'] - self.slippage
                        sl = max(row['ema9'], row['ema15'])
                        risk = sl - entry_price
                        if risk <= 0: break
                        tp = entry_price - 2 * risk
                        entry_time = row['time']
                        trade_opened = True
                        break

                if trade_opened:
                    risk_amount = self.balance * self.risk_per_trade

                    for k in range(j, len(df_1m)):
                        price = df_1m.iloc[k]['close']
                        exit_time = df_1m.iloc[k]['time']

                        if direction == "buy":
                            if price <= sl:
                                self.balance -= risk_amount
                                result = "loss"
                                break
                            elif price >= tp:
                                self.balance += 2 * risk_amount
                                result = "win"
                                break
                        else:
                            if price >= sl:
                                self.balance -= risk_amount
                                result = "loss"
                                break
                            elif price <= tp:
                                self.balance += 2 * risk_amount
                                result = "win"
                                break

                    self.trades.append({
                        'time': entry_time,
                        'direction': direction,
                        'entry': round(entry_price, 2),
                        'sl': round(sl, 2),
                        'tp': round(tp, 2),
                        'exit_price': round(price, 2),
                        'result': result,
                        'balance': round(self.balance, 2)
                    })

                    self.equity_curve.append(self.balance)

        mt5.shutdown()

    # This method visualizes equity curve and prints performance statistics of the backtest
    def show_results(self):
        results_df = pd.DataFrame(self.trades)
        results_df.to_csv("backtest_trades.csv", index=False)

        plt.figure(figsize=(10, 5))
        plt.plot(self.equity_curve, label='Equity')
        plt.title("Equity Curve - EMA 9/15 + Engulfing Backtest")
        plt.xlabel("Trade #")
        plt.ylabel("Balance ($)")
        plt.grid()
        plt.legend()
        plt.tight_layout()
        plt.show()

        total_trades = len(results_df)
        wins = len(results_df[results_df['result'] == 'win'])
        losses = len(results_df[results_df['result'] == 'loss'])
        win_rate = (wins / total_trades) * 100 if total_trades > 0 else 0
        average_profit = results_df['balance'].diff().mean() if total_trades > 1 else 0
        drawdown = max([max(self.equity_curve[:i+1]) - self.equity_curve[i] for i in range(len(self.equity_curve))]) if self.equity_curve else 0

        print(f"Total Trades: {total_trades}")
        print(f"Wins: {wins}, Losses: {losses}")
        print(f"Win Rate: {win_rate:.2f}%")
        print(f"Average Profit per Trade: ${average_profit:.2f}")
        print(f"Max Drawdown: ${drawdown:.2f}")


# === Run Backtest ===
if __name__ == "__main__":
    strategy = BacktestStrategy()
    strategy.run()
    strategy.show_results()
