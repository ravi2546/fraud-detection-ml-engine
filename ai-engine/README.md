Fraud Prevention AI Engine (ML-based POC)

This is a proof-of-concept (PoC) for an AI/ML-powered fraud detection engine.
It upgrades the previous rule-based agents to machine learning models while keeping the same API and response structure.

Tech stack & versions

Tech Stack

Python 3.14

FastAPI 0.101.0

Uvicorn 0.23.3

Pydantic 2.2.0

scikit-learn 1.3.3

pandas 2.1.1

joblib 1.3.2

Requests 2.32.0 (optional, for integration/testing)

🟢 PART 1 — RUN THE SYSTEM (Step by Step)
1️⃣ Start AI Engine (Python)
📂 Go to AI engine:

cd fraud-prevention-ml-model/ai-engine


🔁 Activate venv:

source venv/bin/activate


▶️ Run FastAPI:

uvicorn main:api --reload --port 8001


✅ Verify

Open browser:

http://localhost:8001/docs


You should see:

/check-fraud endpoint

Swagger UI

💡 This itself is a WOW moment.

***********************Testing

Low-risk transaction
curl -X POST http://localhost:8080/api/transaction \
-H "Content-Type: application/json" \
-d '{
  "customerId": "C1",
  "amount": 10000,
  "location": "India",
  "deviceId": "DEVICE1",
  "merchant": "Groceries"
}'

Response :
{"transaction":{"customerId":"C1","amount":10000.0,"merchant":"Groceries","location":"India","deviceId":"DEVICE1"},"behavioral_risk":8.641836801955807E-21,"behavioral_reason":"Predicted behavioral risk: 0.00","geo_risk":0.25619601365371536,"geo_reason":"Predicted geo risk: 0.26","device_risk":0.5146105958743221,"device_reason":"Predicted device risk: 0.51","final_risk":0.23124198285841124,"decision":"LOW_RISK","action":"ALLOW_TRANSACTION"}

***********************Testing

Mid-risk transaction
curl -X POST http://localhost:8080/api/transaction \
-H "Content-Type: application/json" \
-d '{
  "customerId": "C2",
  "amount": 40000,
  "location": "Pakistan",
  "deviceId": "DEVICE2",
  "merchant": "Electronics"
}'

Response
{"transaction":{"customerId":"C2","amount":40000.0,"merchant":"Electronics","location":"Pakistan","deviceId":"DEVICE2"},"behavioral_risk":0.500000108979421,"behavioral_reason":"Predicted behavioral risk: 0.50","geo_risk":0.25619601365371536,"geo_reason":"Predicted geo risk: 0.26","device_risk":0.5146105958743221,"device_reason":"Predicted device risk: 0.51","final_risk":0.43124202645017967,"decision":"MID_RISK","action":"ALLOW_TRANSACTION"}

***********************Testing

High-risk transaction
curl -X POST http://localhost:8080/api/transaction \
-H "Content-Type: application/json" \
-d '{
  "customerId": "C7",
  "amount": 500000,
  "location": "Nigeria",
  "deviceId": "UNKNOWN_DEVICE",
  "merchant": "Luxury"
}'

Repsonse : 
{"transaction":{"customerId":"C7","amount":500000.0,"merchant":"Luxury","location":"Nigeria","deviceId":"UNKNOWN_DEVICE"},"behavioral_risk":1.0,"behavioral_reason":"Predicted behavioral risk: 1.00","geo_risk":0.25619601365371536,"geo_reason":"Predicted geo risk: 0.26","device_risk":0.5146105958743221,"device_reason":"Predicted device risk: 0.51","final_risk":0.6312419828584113,"decision":"HIGH_RISK","action":"BLOCK_TRANSACTION"}%    

**************Explaination

Each agent (behavioral, geo, device) now uses a trained ML model to predict risk probability.

decision_agent.py aggregates the risk scores:

fraud_probability = (behavioral_risk + geo_risk + device_risk) / 3
decision = "BLOCK" if fraud_probability > 0.7 else "ALLOW"


High-risk transactions trigger multiple protective actions.

API structure is unchanged from the rule-based version — clients see the same response.

💡 Future Enhancements:

Replace RandomForest with XGBoost / LightGBM / deep learning models

Add LLM-based agents for contextual or textual fraud signals

Real-time online learning for adaptive risk scoring

Integration with historical transaction datasets for more accurate predictions

Project Structure
fraud-prevention-ai/
├── ai-engine/          # Python FastAPI engine
│   ├── main.py
│   ├── behavioral_agent.py
│   ├── geo_agent.py
│   ├── device_agent.py
│   ├── decision_agent.py   # Aggregates ML agent scores
│   ├── orchestrator.py
│   ├── state.py
│   ├── train_agents.py     # ML training script
│   ├── data/               # Historical transaction data
│   ├── models/             # Saved ML models (.joblib)
│   └── venv/
└── backend-java/       # Placeholder for future Java services
