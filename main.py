from src.agents import TradingAgent
from src.pipeline import clean_market_data


market_data = [
    {"symbol": "BTC", "price": 60000, "volatility": 0.2, "volume": 1000000},
    {"symbol": "ETH", "price": 3000, "volatility": 0.5, "volume": 500000},
    {"symbol": "SOL", "price": 9000, "volatility": 0.8, "volume": 800000},
    {"symbol": "XRP", "price": None, "volatility": 0.3, "volume": 300000},
    {"symbol": "DOGE", "price": -10, "volatility": 0.9, "volume": 10000}
]

clean_assets = clean_market_data(market_data)

agent = TradingAgent()

results = agent.analyze_market(clean_assets)

for result in results:
    print(result.summary)