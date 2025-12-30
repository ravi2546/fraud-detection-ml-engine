from joblib import load
import os
import pandas as pd

model_path = os.path.join(os.path.dirname(__file__), "models/geo_model.joblib")
geo_model = load(model_path)

def geo_agent(state):
    txn = state["transaction"]

    df = pd.DataFrame([{
        "location": txn["location"]
    }])

    df = pd.get_dummies(df)

    for col in geo_model.feature_names_in_:
        if col not in df.columns:
            df[col] = 0

    df = df[geo_model.feature_names_in_]

    risk = geo_model.predict_proba(df)[0][1]

    return {
        "geo_risk": float(risk),
        "geo_reason": f"Predicted geo risk: {risk:.2f}"
    }
