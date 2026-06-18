# Bitcoin Signal Filter with Machine Learning in Python

A modular, end-to-end pipeline that filters Bitcoin trade signals using XGBoost. Rule-based technical analysis generates trade candidates; a trained ML classifier scores each one with a win probability and discards low-confidence setups.

---

## How It Works

```
download_data() → feature_engineering() → signal_generation()
      → create_labels() → train_model() → filter signals → save outputs
```

**Stage 1 — Rule-based signal generation**
Identifies potential trade setups using EMA crossover, RSI, and momentum conditions.

**Stage 2 — ML probability filter**
Scores each setup with a win probability. Only signals above `PROBABILITY_THRESHOLD` pass through.

---

## Project Structure

```
btc_ml_filter/
│
├── main.py
├── config.py
│
├── data/
│   ├── trades_dataset.csv
│   ├── filtered_trades.csv
│   └── ML_filtered_trades.csv
│
├── models/
│   └── xgb_signal_filter.pkl
│
├── plots/
│   ├── signals.png
│   ├── probabilities.png
│   └── feature_importance.png
│
└── src/
    ├── download_data.py
    ├── feature_engineering.py
    ├── signal_generation.py
    ├── create_labels.py
    ├── train_model.py
    └── visualize.py
```

---

## Quickstart

**1. Clone the repository**
```bash
git clone https://github.com/yourusername/btc_ml_filter.git
cd btc_ml_filter
```

**2. Create and activate a virtual environment**
```bash
python3 -m venv .venv
source .venv/bin/activate        # macOS / Linux
.venv\Scripts\activate           # Windows
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the pipeline**
```bash
python main.py
```

---

## Configuration

All parameters are controlled from a single file — no hunting through pipeline code to change a value.

```python
# config.py

SYMBOL = "BTCUSDT"       # Trading pair
INTERVAL = "1h"           # Candle timeframe

LOOKAHEAD_BARS = 24       # How far ahead to evaluate trade outcome
TARGET_RETURN = 0.01      # Minimum return to label a trade as profitable (1%)

PROBABILITY_THRESHOLD = 0.5   # Minimum ML confidence to approve a signal
```

| Parameter | Default | Description |
|---|---|---|
| `SYMBOL` | `BTCUSDT` | Binance trading pair |
| `INTERVAL` | `1h` | Candle timeframe (`15m`, `1h`, `4h`, `1d`) |
| `LOOKAHEAD_BARS` | `24` | Forward window for label generation |
| `TARGET_RETURN` | `0.01` | Profit threshold for positive label |
| `PROBABILITY_THRESHOLD` | `0.5` | ML filter cutoff |

---

## Features Used by the Model

| Feature | Description |
|---|---|
| `rsi` | Momentum strength (14-period) |
| `ema_fast` | Short-term trend direction (9-period) |
| `ema_slow` | Long-term trend direction (21-period) |
| `volatility` | Rolling standard deviation of returns |
| `volume_ratio` | Current volume vs. 20-period average |
| `momentum` | Price change over last 5 candles |

---

## Output Artifacts

Each run produces a complete set of outputs:

**Data**
- `data/trades_dataset.csv` — full dataset with features and labels
- `data/filtered_trades.csv` — rule-based signal candidates
- `data/ML_filtered_trades.csv` — signals that passed the ML filter

**Model**
- `models/xgb_signal_filter.pkl` — saved XGBoost classifier

**Charts**
- `plots/signals.png` — BTC price with raw and filtered signals overlaid
- `plots/probabilities.png` — win probability distribution across all signals
- `plots/feature_importance.png` — which features the model weighted most

---

## Dependencies

```
pandas
numpy
requests
ta
scikit-learn
xgboost
matplotlib
```

Install all at once:
```bash
pip install pandas numpy requests ta scikit-learn xgboost matplotlib
```

Or generate a requirements file after installing:
```bash
pip freeze > requirements.txt
```

---

## Important Notes

**This is a research system, not a live trading bot.**
- Results are based on historical data and have not been validated for live deployment
- The pipeline does not account for slippage, trading fees, or execution latency
- Always run walk-forward testing on out-of-sample data before drawing conclusions
- Never risk real capital on a strategy that hasn't been properly validated

---

## License

MIT License — free to use, modify, and distribute.
