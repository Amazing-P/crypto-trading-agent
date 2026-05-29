market_data = [
    {"symbol": "BTC", "price": 60000, "volatility": 0.2, "volume": 1000000},
    {"symbol": "ETH", "price": 3000, "volatility": 0.5, "volume": 500000},
    {"symbol": "SOL", "price": 9000, "volatility": 0.8, "volume": 800000},
    {"symbol": "XRP", "price": None, "volatility": 0.3, "volume": 300000},
    {"symbol": "DOGE", "price": -10, "volatility": 0.9, "volume": 10000},
]




def clean_market_data(data):
    
    market_asset = []

    for data in market_data:

        price = data["price"]

        if price is None or price <= 0:
            continue 

        symbol = data["symbol"].upper()
       
        volatility = data["volatility"]

        volume = data["volume"]

        market_asset .append({
        "symbol": symbol,
        "price": price,
        "volatility": volatility,
        "volume": volume
    })

    return market_asset

MarketAsset = clean_market_data(market_data)

#print(MarketAsset)
print(MarketAsset)





    





    
   
