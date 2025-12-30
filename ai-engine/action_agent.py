from state import FraudState

def action_agent(state):
    if state["decision"] == "HIGH_RISK":
        action = "BLOCK_TRANSACTION"
    else:
        action = "ALLOW_TRANSACTION"

    return {"action": action}
    
