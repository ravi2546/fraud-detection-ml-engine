# Fraud Prevention AI Engine (ML-based POC)

## Overview
This is a proof-of-concept (PoC) for an AI/ML-powered fraud detection engine.
It upgrades the previous rule-based agents(https://github.com/ravi2546/fraud-detection-rules-engine) to machine learning models while keeping the same API and response structure.

Tech stack & versions

Tech Stack

Python 3.14

FastAPI 0.101.0

Uvicorn 0.23.3

Pydantic 2.2.0

scikit-learn 1.3.3

pandas 2.1.1

joblib 1.3.2

🟢 PART 1 — RUN THE SYSTEM (Step by Step)
1️⃣ Start AI Engine (Python)

📂 Go to AI engine:

cd fraud-prevention-ai/ai-engine


🔁 Activate virtual environment:

source venv/bin/activate


▶️ Run FastAPI:

uvicorn main:api --reload --port 8001


✅ Verify

Open browser:

http://localhost:8001/docs

You should see:

/check-fraud endpoint

Swagger UI

🟢 PART 2 — TRAIN AI MODELS

The ML agents need training before predicting:

python train_agents.py


This will:

Train behavioral, geo, and device models using historical transaction data.

Save models in models/ directory (.joblib files).

You can use your own dataset in data/transaction_data.csv.

Test 1 — Low-risk transaction
curl -X POST http://localhost:8001/check-fraud \
  -H "Content-Type: application/json" \
  -d '{
    "customerId": "C1",
    "amount": 90000,
    "merchant": "Electronics",
    "location": "India",
    "deviceId": "NEW_DEVICE"
  }'


Example Response:

{
  "transaction": {
    "customerId": "C1",
    "amount": 90000.0,
    "merchant": "Electronics",
    "location": "India",
    "deviceId": "NEW_DEVICE"
  },
  "behavioral_risk": 0.62,
  "behavioral_reason": "Predicted behavioral risk: 0.62",
  "geo_risk": 0.12,
  "geo_reason": "Predicted geo risk: 0.12",
  "device_risk": 0.88,
  "device_reason": "Predicted device risk: 0.88",
  "fraud_probability": 0.54,
  "decision": "ALLOW",
  "actions": ["TRANSACTION_APPROVED"]
}

Test 2 — High-risk transaction
curl -X POST http://localhost:8001/check-fraud \
  -H "Content-Type: application/json" \
  -d '{
    "customerId": "C1",
    "amount": 90000,
    "merchant": "Electronics",
    "location": "Pakistan",
    "deviceId": "NEW_DEVICE"
  }'


Example Response:

{
  "transaction": {
    "customerId": "C1",
    "amount": 90000.0,
    "merchant": "Electronics",
    "location": "Pakistan",
    "deviceId": "NEW_DEVICE"
  },
  "behavioral_risk": 0.62,
  "behavioral_reason": "Predicted behavioral risk: 0.62",
  "geo_risk": 0.85,
  "geo_reason": "Predicted geo risk: 0.85",
  "device_risk": 0.88,
  "device_reason": "Predicted device risk: 0.88",
  "fraud_probability": 0.78,
  "decision": "BLOCK",
  "actions": ["TRANSACTION_BLOCKED","CARD_FROZEN","CUSTOMER_ALERT_SENT","SOC_ALERT_RAISED"]
}

💡 How it Works

Each agent (behavioral, geo, device) now uses a trained ML model to predict risk probability.

decision_agent.py aggregates the risk scores:

fraud_probability = (behavioral_risk + geo_risk + device_risk) / 3
decision = "BLOCK" if fraud_probability > 0.7 else "ALLOW"


High-risk transactions trigger multiple protective actions.

Same API structure as rule-based version — no changes for clients.



The POC contains two main components:

1. **Python AI Engine (Rule-Based)**  
   - Implements behavioral, geo-location, and device risk analysis.
   - Exposes a REST API for transaction evaluation.
   - Built using **FastAPI 0.101.0** for quick demonstration.
   - Runs on **Python 3.11+**.

2. **Java Integration Service**  
   - Provides integration with backend banking systems.
   - Accepts transaction requests and communicates with the Python engine.
   - Built using **Java 17** and **Spring Boot 3.2.0**.

> ⚠️ Note: Current implementation is **AI-ML-based**. Future enhancements may include machine LLM-enhanced fraud scoring.

---

## Features

- Behavioral Risk: Flags high-value transactions.
- Geo Risk: Flags foreign or unusual locations.
- Device Risk: Flags transactions from unknown devices.
- Overall Fraud Score: Calculates combined risk and decision.
- Decision Actions: BLOCK or ALLOW transaction, with corresponding alerts.

---

## Technology Stack & Versions

| Component        | Technology      | Version       |
|-----------------|----------------|---------------|
| Python Engine    | Python         | 3.11+         |
| Python Web API   | FastAPI        | 0.101.0       |
| Python Models    | Pydantic       | 2.2.0         |
| Java Service     | Java           | 17            |
| Java Framework   | Spring Boot    | 3.2.0         |
| Build Tool       | Maven          | 4.0.0+        |
| API Communication| REST           | N/A           |
| Local Deployment | Docker (optional)| 24.0+       |

---

## Getting Started

### Python Engine
```bash
cd ai-engine
python -m venv venv
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows
pip install -r requirements.txt
uvicorn main:api --reload --port 8001


### Java Service

cd java-backend
./mvnw spring-boot:run

curl -X POST http://localhost:8001/check-fraud \
  -H "Content-Type: application/json" \
  -d '{
    "customerId": "C1",
    "amount": 90000,
    "merchant": "Electronics",
    "location": "India",
    "deviceId": "NEW_DEVICE"
  }'

Project Structure
fraud-prevention-ai/
├─ ai-engine/           # Python rule-based engine
├─ java-backend/        # Java Spring Boot integration
├─ README.md
├─ .gitignore
