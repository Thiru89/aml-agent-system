from langgraph.graph import StateGraph
from agents.researcher import run_research
from agents.behavioral import run_behavior
from agents.network import run_network
from scoring.risk_model import calculate_risk
from llm.sar_generator import generate_sar
from config.settings import RISK_THRESHOLD


def investigation_workflow(state: dict):
    print("Starting investigation...")

    research = run_research(state)
    behavior = run_behavior(state)
    network = run_network(state)

    risk = calculate_risk(research, behavior, network)

    result = {
        "research": research,
        "behavior": behavior,
        "network": network,
        "risk": risk,
    }

    # Decision
    if risk > RISK_THRESHOLD:
        result["status"] = "REVIEW_REQUIRED"
    else:
        result["status"] = "AUTO_APPROVED"

    # Generate SAR
    result["sar"] = generate_sar(result)

    return result


graph = StateGraph()
graph.add_node("investigation", investigation_workflow)
graph.set_entry_point("investigation")

app = graph.compile()