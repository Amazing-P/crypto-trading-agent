

from src.models import AnalysisResult


from src.analysis import (
    calculate_profit,
    generate_signal,
    calculate_confidence
)




from src.risk import calculate_risk
from src.prompts import create_market_prompt

from src.llm import generate_ai_summary



class TradingAgent:
    def analyze_asset(self, asset):

        price = asset["price"]
        volatility = asset["volatility"]
        volume = asset["volume"]

        expected_profit = calculate_profit(price)

        signal = generate_signal(expected_profit)

        risk = calculate_risk(volatility)
        
        confidence = calculate_confidence(volume, volatility)

        prompt = create_market_prompt(asset, signal, risk)

        # summary = (f"{asset['symbol']} shows {signal} conditions with {risk}."
        
        #)

        summary = generate_ai_summary(prompt)

        return AnalysisResult(symbol= asset["symbol"],
                                         signal= signal,
                                         risk= risk, 
                                         expected_profit= expected_profit,
                                         confidence= confidence,
                                         volatility= volatility,
                                         prompt= prompt,
                                         summary= summary
                                         )
    

    def analyze_market(self, assets):
        analysis_results = []
        for asset in assets:
            try:
                result = self.analyze_asset(asset)
                analysis_results.append(result)
            except Exception as error:
                print(f"Error processing {asset['symbol']}: {error}")
        return analysis_results