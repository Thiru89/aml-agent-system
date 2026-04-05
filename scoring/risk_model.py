def calculate_risk(r, b, n):
    return round(
        0.4 * r["sanctions_score"] +
        0.3 * b["behavioral_risk"] +
        0.3 * n["network_risk"],
        2
    )