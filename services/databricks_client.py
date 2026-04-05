import random

def run_query(account_id):
    return {
        "volatility": round(random.uniform(0.3, 0.9), 2)
    }