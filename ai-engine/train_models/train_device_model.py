import pandas as pd
from sklearn.linear_model import LogisticRegression
from joblib import dump
import os

DATA_PATH = "../data/transaction_data.csv"
MODEL_PATH = "../models/device_model.joblib"

def train_device():
    df = pd.read_csv(DATA_PATH)

    df = df[["deviceId", "fraud_label"]].dropna()

    df["is_new_device"] = df["deviceId"].apply(
        lambda x: 1 if "NEW" in x else 0
    )

    X = df[["is_new_device"]]
    y = df["fraud_label"]

    model = LogisticRegression()
    model.fit(X, y)

    os.makedirs("../models", exist_ok=True)
    dump(model, MODEL_PATH)

    print("✅ Device model trained")

if __name__ == "__main__":
    train_device()
