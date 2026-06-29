from engine.trade_engine import TradeEngine

engine = TradeEngine()

sample = {
    "EMA9": 24160,
    "EMA20": 24140,
    "EMA50": 24120,
    "HA_GREEN": True,
    "Close": 24180
}

engine.process(sample)