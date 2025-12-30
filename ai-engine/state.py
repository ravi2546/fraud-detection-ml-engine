from typing import TypedDict, Dict, Any

class FraudState(TypedDict):
    transaction: Dict[str, Any]

    behavioral_risk: float
    behavioral_reason: str

    geo_risk: float
    geo_reason: str

    device_risk: float
    device_reason: str

    final_risk: float
    decision: str
    action: str
