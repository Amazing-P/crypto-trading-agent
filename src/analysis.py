#analysis engine

def calculate_profit(price):
    profit = price * 1.6
    return profit

def generate_signal(profit):
    if profit > 50000:
        return " STRONG SELL "
    elif profit > 10000:
        return "TAKE PROFIT"
    return "HOLD"


def calculate_confidence(volume: float, volatility: float):
    confidence = volume / (volatility * 1000000) 
    confidence = max(0.0, min(confidence, 0.1))
    return round(confidence, 2)


