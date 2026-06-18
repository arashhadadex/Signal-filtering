import ta

def create_features(df):

    df["rsi"] = ta.momentum.RSIIndicator(df["close"], window=14).rsi()

    df["ema_fast"] = df["close"].ewm(span=20).mean()
    df["ema_slow"] = df["close"].ewm(span=50).mean()

    df["volatility"] = (df["close"].pct_change().rolling(24).std())

    df["volume_ratio"] = (df["volume"] / df["volume"].rolling(20).mean())

    df["momentum"] = (df["close"] / df["close"].shift(10))

    df.dropna(inplace=True)
    
    
    return df
