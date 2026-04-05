def generate_sar(data):
    return f"""
    Suspicious Activity Report

    Risk Score: {data['risk']}

    Findings:
    - Sanctions: {data['research']['sanctions_score']}
    - Behavioral Risk: {data['behavior']['behavioral_risk']}
    - Network Risk: {data['network']['network_risk']}

    Recommendation:
    {'File SAR immediately' if data['risk'] > 0.7 else 'Monitor account'}
    """