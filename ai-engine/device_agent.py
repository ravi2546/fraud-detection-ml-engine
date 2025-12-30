from joblib import load
import os
import pandas as pd

model_path = os.path.join(os.path.dirname(__file__), "models/device_model.joblib")
device_model = load(model_path)

def device_agent(state):
    txn = state["transaction"]

    df = pd.DataFrame([{
        "deviceId": txn["deviceId"]
    }])

    df = pd.get_dummies(df)

    for col in device_model.feature_names_in_:
        if col not in df.columns:
            df[col] = 0

    df = df[device_model.feature_names_in_]

    risk = device_model.predict_proba(df)[0][1]

    return {
        "device_risk": float(risk),
        "device_reason": f"Predicted device risk: {risk:.2f}"
    }
