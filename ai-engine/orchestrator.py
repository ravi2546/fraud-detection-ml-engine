from langgraph.graph import StateGraph
from state import FraudState

from behavioral_agent import behavioral_agent
from geo_agent import geo_agent
from device_agent import device_agent
from decision_agent import decision_agent
from action_agent import action_agent

# -----------------------------
# Fraud Detection Agent Graph
# -----------------------------

graph = StateGraph(FraudState)

# Agent Nodes (ML-powered)
graph.add_node("behavior", behavioral_agent)
graph.add_node("geo", geo_agent)
graph.add_node("device", device_agent)

# Decision + Action
graph.add_node("decision", decision_agent)
graph.add_node("action", action_agent)

# Entry Point
graph.set_entry_point("behavior")

# Sequential Flow
graph.add_edge("behavior", "geo")
graph.add_edge("geo", "device")
graph.add_edge("device", "decision")
graph.add_edge("decision", "action")

# Compile graph
app = graph.compile()
