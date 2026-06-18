import matplotlib.pyplot as plt
import pandas as pd

def plot_signals(df, signal_rows, filtered):

    plt.figure(figsize=(18,8))

    plt.plot(df["open_time"], df["close"], linewidth=1)
    
    plt.scatter(signal_rows["open_time"], signal_rows["close"], marker="^", s=120, label="Raw")

    plt.scatter(filtered["open_time"], filtered["close"], marker="o", s=180, label="ML Approved")

    plt.legend()

    plt.savefig("plots/signals.png", dpi=300, bbox_inches="tight")

    plt.close()
    
def plot_probabilities(signal_rows):

    plt.figure(figsize=(10,5))

    plt.hist(signal_rows["win_probability"], bins=20)

    plt.savefig("plots/probabilities.png", dpi=300, bbox_inches="tight")

    plt.close()
    
def plot_feature_importance(model, features):

    importance = pd.DataFrame({"feature": features, "importance": model.feature_importances_})

    importance.sort_values("importance", inplace=True)

    importance.plot.barh(x="feature", y="importance")

    plt.savefig("plots/feature_importance.png", dpi=300, bbox_inches="tight")

    plt.close()