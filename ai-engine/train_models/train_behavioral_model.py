import pandas as pd
from sklearn.linear_model import LogisticRegression
from joblib import dump
import os

DATA_PATH = "../data/transaction_data.csv"
MODEL_PATH = "../models/behavioral_model.joblib"

def train_behavioral():
    df = pd.read_csv(DATA_PATH)

    # Keep only required columns
    df = df[["amount", "fraud_label"]]

    # Drop missing values
    before = len(df)
    df = df.dropna()
    after = len(df)

    print(f"Behavioral model: dropped {before - after} rows due to NaN")

    X = df[["amount"]]
    y = df["fraud_label"]

    model = LogisticRegression()
    model.fit(X, y)

    os.makedirs("../models", exist_ok=True)
    dump(model, MODEL_PATH)

    print("✅ Behavioral model trained")

if __name__ == "__main__":
    train_behavioral()
