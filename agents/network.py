from services.graph_client import analyze_connections

def run_network(state):
    account_id = state.get("account_id")

    result = analyze_connections(account_id)

    return result