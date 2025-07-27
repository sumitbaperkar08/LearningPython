from datetime import datetime, timedelta
import MetaTrader5 as mt5
import pandas as pd
import requests
import socket
import math
import time
import sys

class Strategy_1:
    def __init__(self,symbol,login,server,password):
        self.__symbol = symbol
        self.__login = login
        self.__server = server
        self.__password = password
        self.__Balance = 0
        self.signal = {
            "signal" : None,
            "daily_support" : 0,
            "first_tp" : 0,
            "second_tp" : 0,
            "sl_price" : 0,
            "entry_price" : 0
        }

    def is_connected(self, host="8.8.8.8", port=53, timeout=3):
        try:
            socket.setdefaulttimeout(timeout)
            socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect((host, port))
            return True
        except socket.error as ex:
            print("❌ No Internet Connection:", ex)
            return False

    def send_alert(self, message):
        bot_token = "8026021615:AAFSSesxoBiI-F5_7qHasZ0EBQny_YBG0uo"
        chat_id = "8026021615"
        url = f'https://api.telegram.org/bot{bot_token}/sendMessage'
        payload = {'chat_id': chat_id,'text': message}
        requests.post(url, data=payload)
        print("✅ Message Send on Telegram.")

    def initialize_mt5(self):
        if not mt5.initialize(login=self.__login, server=self.__server, password=self.__password):
            raise RuntimeError(f"❌ Failed to connect MT5 ‼️: {mt5.last_error()}")
        if not mt5.symbol_select(self.__symbol,True):
            mt5.shutdown()
            sys.exit()
            raise RuntimeError(f"❌ Failed to select symbol {self.__symbol} ‼️")
        else:
            account_info = mt5.account_info().balance()
            if account_info is None:
                raise RuntimeError("❌ Failed to retrieve account info.")
            else:
                self.__Balance = account_info.balance()

    def fetch_data(self, timeframe, from_date=None,to_date=None,bars=None):
        if from_date is None and bars is not None:
            rates = pd.DataFrame(mt5.copy_rates_from_pos(self.__symbol,timeframe, 0, bars))
        elif from_date is not None and bars is not None:
            rates = pd.DataFrame(mt5.copy_rates_from(self.__symbol, timeframe, from_date, bars))
        elif from_date is not None and to_date is not None:
            rates = pd.DataFrame(mt5.copy_rates_range(self.__symbol, timeframe, from_date, to_date))
        if rates is None:
            raise RuntimeError(f"❌ Failed to fetch the Data ‼️ Check Symbol {self.__symbol} or timeframe")
        df = pd.DataFrame(rates)
        df['time'] = pd.to_datetime(df['time'], unit='s')
        df.drop(["tick_volume","spread","real_volume"],axis=1,inplace = True)
        df.loc[1:, 'open'] = df['close'].shift(1).iloc[1:]
        return df

    def candle_stats(self,candle):
        high_ = candle["high"]
        low_ = candle["low"]
        open_ = candle["open"]
        close_ = candle["close"]
        body_ = abs(close_ - open_)
        range_ = high_ - low_
        upper_wick = high_ - max(open_, close_)
        lower_wick = min(open_, close_) - low_
        return body_, range_, upper_wick, lower_wick

    def detect_pattern(self, time_frame, from_date=None, to_date=None, bars=None):
        df = self.fetch_data(time_frame, from_date, to_date, bars)
        if df is None or len(df) < 2:
            print("Not enough data to detect pattern")
        curr_c = df.iloc[-1]
        perv_c = df.iloc[-2]
        if (perv_c["open"] > perv_c["close"] and curr_c["open"] < curr_c["close"] and curr_c["close"] > perv_c["open"]) :
            self.send_alert("⬆️ Bullish Pattern Found 👀‼️")
            self.signal["first_tp"] = curr_c["high"]
            self.signal["daily_support"] = curr_c["open"]
            self.signal["signal"] = "long"
        elif (perv_c["open"] < perv_c["close"] and curr_c["open"] > curr_c["close"] and curr_c["close"] < perv_c["open"]) :
            self.send_alert("⬇️ Bearish Pattern Found 👀‼️")
            self.signal["first_tp"] = curr_c["low"]
            self.signal["daily_support"] = curr_c["open"]
            self.signal["signal"] = "short"
        return False

    def detect_support(self, time_frame,from_date=None,to_date=None,bars=None):
        df = self.fetch_data(time_frame,from_date,to_date,bars)
        if df is None or len(df) < 3:
            print("Not enough data to detect pattern")
        supp_list = []
        for i in range(len(df)-1, 1,  -1):
            c1 = df.iloc[i]
            c2 = df.iloc[i-1]
            if self.signal["signal"] == "long" and c2["open"] > c2["close"] and c1["open"] < c1["close"] :
                price = c2["close"]
                supp_list.append({"type": "bullish","price": price})
                self.send_alert(f"⬆️ Bullish Support Found 👀‼️ Price :{price}")
                break
            elif self.signal["signal"] == "short" and c2["open"] < c2["close"] and c1["open"] > c1["close"] :

                price = c2["close"]
                supp_list.append({"type": "bearish","price": price})
                self.send_alert(f"⬇️ Bearish Support Found 👀‼️ Price :{price}")
                break
        return supp_list

    def detect_fvg(self, time_frame, from_date=None, to_date=None, bars=None):
        df = self.fetch_data(time_frame, from_date, to_date, bars)
        if df is None or len(df) < 3:
            print("Not enough data to detect pattern")
        fvg_list = []
        for i in range(len(df)-1,2,-1):
            c1 = df.iloc[i-1]
            c3 = df.iloc[i-3]
            if self.signal["signal"] == "long" and c1["low"] > c3["high"]:
                fvg_list.append({"type": "bullish","candle_index": i,"fvg_level": c1["low"],"gap_range": (c3["high"], c1["low"])})
                self.send_alert(f"Bullish FVG Found 👀‼️ Price :{fvg_list["fvg_level"]}")
            elif self.signal["signal"] == "short" and c1["high"] < c3["low"]:
                fvg_list.append({"type": "bearish","candle_index": i,"fvg_level": c1["high"],"gap_range": (c1["high"], c3["low"])})
                self.send_alert(f"Bearish FVG Found 👀‼️ Price:{fvg_list["fvg_level"]}")
        if not fvg_list:
            self.send_alert(f"No FVG Found At {time_frame} ‼️")
        return fvg_list

    def touch_price(self, tolerance = 0.1):
        supp_D1 = self.signal["daily_support"]
        supp_4H = self.detect_support(mt5.TIMEFRAME_H4,bar=10)
        supp_1H = self.detect_support(mt5.TIMEFRAME_H4,bars=30)
        fvg_4H = self.detect_fvg(mt5.TIMEFRAME_H4,bars=10)
        fvg_1H = self.detect_fvg(mt5.TIMEFRAME_H1,bars=30)
        tick  = mt5.symbol_info_tick(self.__symbol)
        if tick is None:
            print("Failed to fetch tick data ‼️")
            return False
        current_price = tick.bid
        signal_type = self.signal["signal"]
        if self.signal["signal"] == "long":
            if abs(current_price < (supp_D1 + tolerance)):
                self.send_alert(f"{self.__symbol} touch the Daily Support :{i} ‼️. Now looking for CHoCH 👀")
                return True
            else:
                False
            for i in supp_4H :
                if i > supp_D1:
                    if abs(current_price < (i + tolerance)):
                        self.send_alert(f"{self.__symbol} touch the 4H Support :{i} ‼️. Now looking for CHoCH 👀")
                        return True
                    else:
                        False
                else:
                    False
            for i in supp_1H :
                if i > supp_D1:
                    if abs(current_price < (i + tolerance)):
                        self.send_alert(f"{self.__symbol} touch the 1H Support :{i} ‼️. Now looking for CHoCH 👀")
                        return True
                    else:
                        False
                else:
                    False
            for i in fvg_4H :
                if i > supp_D1:
                    if abs(current_price < (i + tolerance)):
                        self.send_alert(f"{self.__symbol} touch the 4H FVG :{i} ‼️. Now looking for CHoCH 👀")
                        return True
                    else:
                        False
                else:
                    False
            for i in fvg_1H :
                if i > supp_D1:
                    if abs(current_price < (i + tolerance)):
                        self.send_alert(f"{self.__symbol} touch the 1H FVG :{i} ‼️. Now looking for CHoCH 👀")
                        return True
                    else:
                        False
                else:
                    False
        if self.signal["signal"] == "short":
            if abs(current_price > (supp_D1 - tolerance)):
                self.send_alert(f"{self.__symbol} touch the Daily Support :{i} ‼️. Now looking for CHoCH 👀")
                return True
            else:
                False
            for i in supp_4H :
                if i < supp_D1:
                    if abs(current_price > (i - tolerance)):
                        self.send_alert(f"{self.__symbol} touch the 4H Support :{i} ‼️. Now looking for CHoCH 👀")
                        return True
                    else:
                        False
                else:
                    False
            for i in supp_1H :
                if i < supp_D1:
                    if abs(current_price > (i - tolerance)):
                        self.send_alert(f"{self.__symbol} touch the 1H Support :{i} ‼️. Now looking for CHoCH 👀")
                        return True
                    else:
                        False
                else:
                    False
            for i in fvg_4H :
                if i < supp_D1:
                    if abs(current_price > (i - tolerance)):
                        self.send_alert(f"{self.__symbol} touch the 4H FVG :{i} ‼️. Now looking for CHoCH 👀")
                        return True
                    else:
                        False
                else:
                    False
            for i in fvg_1H :
                if i < supp_D1:
                    if abs(current_price > (i - tolerance)):
                        self.send_alert(f"{self.__symbol} touch the 1H FVG :{i} ‼️. Now looking for CHoCH 👀")
                        return True
                    else:
                        False
                else:
                    False

    def identify_choch(self):
        df = self.fetch_data(mt5.TIMEFRAME_M1,bars=100)
        if df is None or len(df) < 6:
            print("Not enough data to detect CHoCH")
        high = []
        low = []
        for i in range(len(df)-1,4,-1):
            c1 = df.iloc[i]
            c2 = df.iloc[i-1]
            c3 = df.iloc[i-2]
            c4 = df.iloc[i-3]
            c5 = df.iloc[i-4]
            if c1["high"] < c2["high"] > c3["high"] and c2["high"] > c4["high"] and c2["high"] > c5["high"]:
                high.append([c2["high"]])
            elif c1["low"] > c2["low"] < c3["low"] and c2["low"] < c4["low"] and c2["low"] < c5["low"]:
                low.append([c2["low"]])
        if len(high) >= 2 and len(low) >= 2:
            last_high = high[0][1]
            curr_l = low[0][1]
            perv_l = low[1][1]
            if curr_l < perv_l:
                for i in range(len(df)-1, 0, -1):
                    curr_c = df.iloc[i]
                    if curr_c["high"] > last_high:
                        self.signal["sl_price"] = perv_l
                        self.send_alert(f"⬆️ Bullish CHoCH Detected. Long at {self.signal["entry_price"]}, SL at {perv_l}")
                        return "long"
        if len(high) >= 2 and len(low) >= 2:
            last_low = low[0][1]
            curr_h = high[0][1]
            perv_h = high[1][1]
            if curr_h > perv_h:
                for i in range(len(df)-1,0,-1):
                    curr_c = df.iloc[i]
                    if curr_c["low"] < last_low:
                        self.signal["sl_price"] = perv_h
                        self.send_alert(f"⬇️ Bearish CHoCH Detected. Short at {self.signal["entry_price"]}, SL at {perv_h}")
                        return "short"

    def fib_level(self):
        if (self.signal["first_tp"] != 0) & (self.signal["sl_price"] != 0) :
            point_a = self.signal["first_tp"]
            point_b = self.signal["sl_price"]
            perc_50 = point_a + point_b/2
            self.signal["entry_price"] = perc_50
        else:
            self.send_alert(f"TP or SL price is empty")

    def lot_size(self):
        if (self.signal["entry_price"] != 0) & (self.signal["sl_price"] != 0) :
            sl_pip = self.signal["entry_price"] - self.signal["sl_price"]
            risk = self.__Balance * 0.1
            if self.__symbol == "XAUUSD" :
                return math.floor(risk/sl_pip)/100
            elif self.__symbol == "USDJPY" :
                return f"{risk/0.68/sl_pip:.2f}"
        else:
            self.send_alert(f"Entry or SL price is empty")

    def place_order(self,):
        pass

    def run(self):
        while True:
            try:
                self.initialize_mt5()
                self.signal["signal"] = self.detect_Pattern(mt5.TIMEFRAME_D1,bars=5)
                if self.signal["signal"] is not None:
                    check_levels = self.touch_price()
                    if check_levels == True :
                        M_signal = self.identify_choch()
                        if self.signal["signal"] == "long":
                            if M_signal == "long":
                                self.place_order()
                            if M_signal == "short":
                                self.plsce_order()
                        else:
                            time.sleep(60)
                else:
                    self.send_alert(f"We are not trading today ‼️")
                    mt5.shutdown()
                    sys.exit()
            except Exception as e:
                self.send_alert(f"⚠️ Error: {e}")
            time.sleep(60)

if __name__ == "__main__":
    strategy = Strategy_1('XAUUSD',5038490864,'MetaQuotes-Demo','V-Iu0jDn')
    strategy.run()