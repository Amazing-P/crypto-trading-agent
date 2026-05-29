from dataclasses import dataclass

#data models

@dataclass
class MarketAsset:
    symbol: str
    price : float
    volatility: float
    volume: float



@dataclass
class AnalysisResult:
    symbol: str
    signal: str
    risk: str
    expected_profit : float
    confidence: float
    volatility: float
    prompt: str
    summary: str
