def generate_signals(df):

    df["signal"] = ((df["rsi"] < 30) | (df["rsi"] > 70) | (df["close"] > df["close"].rolling(10).mean())).astype(int)
    
    return df