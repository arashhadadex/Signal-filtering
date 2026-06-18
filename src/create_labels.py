from config import LOOKAHEAD_BARS
from config import TARGET_RETURN

def create_labels(df):

    df["future_return"] = (
        df["close"]
        .shift(-LOOKAHEAD_BARS)
        /
        df["close"]
    ) - 1

    df["label"] = (
        df["future_return"]
        > TARGET_RETURN
    ).astype(int)
    

    return df