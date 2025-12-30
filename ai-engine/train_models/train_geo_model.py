import pandas as pd
from sklearn.linear_model import LogisticRegression
from joblib import dump
import os

DATA_PATH = "../data/transaction_data.csv"
MODEL_PATH = "../models/geo_model.joblib"

def train_geo():
    df = pd.read_csv(DATA_PATH)

    df = df[["location", "fraud_label"]].dropna()

    df["is_foreign"] = df["location"].apply(
        lambda x: 0 if x == "India" else 1
    )

    X = df[["is_foreign"]]
    y = df["fraud_label"]

    model = LogisticRegression()
    model.fit(X, y)

    os.makedirs("../models", exist_ok=True)
    dump(model, MODEL_PATH)

    print("✅ Geo model trained")

if __name__ == "__main__":
    train_geo()
