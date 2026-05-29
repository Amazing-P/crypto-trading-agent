def create_market_prompt(asset, signal, risk):

    prompt = f"""

You are a crypto market analyst. Analyze the following assets:

symbol: {asset["symbol"]}
price: {asset["price"]}
volatility: {asset["volatility"]}
signal: {signal}
Risk: {risk}

provide a short trading explanation.create_market_prompt
    """

    return prompt

#prompt = create_market_prompt(asset,signal, risk)

# print(prompt)