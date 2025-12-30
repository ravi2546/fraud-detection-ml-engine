from state import FraudState

def decision_agent(state):
    # Collect agent risks
    behavioral = state.get("behavioral_risk", 0)
    geo = state.get("geo_risk", 0)
    device = state.get("device_risk", 0)

    # Weighted average (can tweak weights)
    final_risk = (behavioral*0.4 + geo*0.3 + device*0.3)
    state["final_risk"] = final_risk

    # Decision thresholds
    if final_risk < 0.3:
        decision = "LOW_RISK"
        action = "ALLOW_TRANSACTION"
    elif final_risk < 0.5:
        decision = "MID_RISK"
        action = "REVIEW_TRANSACTION"
    else:
        decision = "HIGH_RISK"
        action = "BLOCK_TRANSACTION"

    state["decision"] = decision
    state["action"] = action
    return {"final_risk": final_risk, "decision": decision, "action": action}
