import requests
import pandas as pd

def download_data():

    url = "https://api.binance.com/api/v3/klines"

    params = {
        "symbol": "BTCUSDT",
        "interval": "1h",
        "limit": 1000
    }
    
    session = requests.Session()
    session.trust_env = False
    headers = {"User-Agent": "Mozilla/5.0"}
    try:
        response = session.get(
            url,
            params=params,
            headers=headers,
            timeout=15,
        )
        response.raise_for_status()
        data = response.json()
    except Exception as e:
        print("Download failed:", e)
        return None
    df = pd.DataFrame(data, columns=[
            "open_time", 
            "open", 
            "high", 
            "low", 
            "close", 
            "volume", 
            "close_time",
            "quote_asset_volume",
            "num_trades",
            "taker_buy_base",
            "taker_buy_quote",
            "ignore"
        ]
    )
    df["open_time"] = pd.to_datetime(df["open_time"],unit="ms")

    for col in ["open","high","low","close","volume"]:
        df[col] = df[col].astype(float)

    return df