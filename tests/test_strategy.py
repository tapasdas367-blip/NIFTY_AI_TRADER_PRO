from strategy.strategy_engine import StrategyEngine

engine = StrategyEngine()

indicator = {

    "EMA9":24210,

    "EMA20":24180,

    "EMA50":24130,

    "HA_GREEN":True,

    "Close":24220

}

result = engine.generate_signal(indicator)

print()

print("Signal      :", result["signal"])

print("Confidence  :", result["confidence"])

print()

print("Reasons")

for r in result["reason"]:

    print("-", r)