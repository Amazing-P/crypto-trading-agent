def calculate_risk(volatility):
    if volatility > 0.7:
        return "HIGH RISK"
    elif volatility > 0.4:
        return "MEDIUM RISK"
    return "LOW RISK"

