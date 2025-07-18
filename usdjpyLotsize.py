def cal_lots(Risk,Sl):
    lot_size = Risk / 0.68 / Sl
    print(f"Lot Size = {lot_size:.2f}")
    return lot_size

R = int(input("Enter Risk (in USD): "))
S = int(input("Enter Stoploss (in pips): "))
cal_lots(R,S)