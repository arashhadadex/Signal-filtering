from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report
import joblib
import pickle

FEATURES = [
    "rsi",
    "volatility",
    "volume_ratio",
    "momentum"
]

def train_model(df):
    features = ["rsi", "volatility", "volume_ratio", "momentum"]
    target= 'label'

    X = df[features]
    y = df[target]
    
    
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )

    model = XGBClassifier(
        n_estimators=200,
        max_depth=4,
        learning_rate=0.05,
        use_label_encoder=False,
        eval_metric="logloss"
    )

    model.fit(X_train, y_train)
    
    predictions = model.predict(X_test)
    print(classification_report(y_test, predictions))

    with open("models/xgb_signal_filter.pkl", "wb") as f:
        pickle.dump(model, f)

    return model