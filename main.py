from src.download_data import download_data
from src.feature_engineering import create_features
from src.signal_generation import generate_signals
from src.create_labels import create_labels
from src.train_model import train_model
from src.visualize import *

from config import PROBABILITY_THRESHOLD

FEATURES = [
    "rsi",
    "volatility",
    "volume_ratio",
    "momentum"
]

# 1. Load data
df = download_data()

if df is None:
    print("No data received. Exiting safely.")
    exit()
# 2. Features
df = create_features(df)

# 3. Strategy signals (only for evaluation later)
df = generate_signals(df)

# 4. Labels (future return classification target)
df = create_labels(df)

# 5. Clean data
df.dropna(inplace=True)

# 6. Save dataset (important for debugging)
df.to_csv("data/trades_dataset.csv", index=False)

# TRAIN MODEL ON FULL DATASET
model = train_model(df)


# APPLY MODEL ONLY ON SIGNAL ROWS
signal_rows = df[df["signal"] == 1].copy()
signal_rows.to_csv("data/filtered_trades.csv", index=False)

signal_rows["win_probability"] = (model.predict_proba(signal_rows[FEATURES])[:,1])

filtered = signal_rows[signal_rows["win_probability"]> PROBABILITY_THRESHOLD]
filtered.to_csv("data/ML_filtered_trades.csv", index=False)

# DEBUG OUTPUTS
print("Total candles:", len(df))
print("Raw Signals:", len(signal_rows))
print("Filtered Signals:", len(filtered))

print("\nLabel distribution (all data):")
print(df["label"].value_counts())

print("\nSignal probability stats:")
print(signal_rows["win_probability"].describe())


# VISUALS
plot_signals(df, signal_rows, filtered)
plot_probabilities(signal_rows)
plot_feature_importance(model, FEATURES)
