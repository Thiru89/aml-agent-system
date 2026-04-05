from services.databricks_client import run_query

def run_behavior(state):
    account_id = state.get("account_id")

    result = run_query(account_id)

    return {
        "behavioral_risk": result["volatility"]
    }