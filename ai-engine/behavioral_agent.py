from joblib import load
import os
import pandas as pd

model_path = os.path.join(os.path.dirname(__file__), "models/behavioral_model.joblib")
behavioral_model = load(model_path)

def behavioral_agent(state):
    txn = state["transaction"]

    df = pd.DataFrame([{
        "amount": txn["amount"]
    }])

    risk = behavioral_model.predict_proba(df)[0][1]

    return {
        "behavioral_risk": float(risk),
        "behavioral_reason": f"Predicted behavioral risk: {risk:.2f}"
    }
