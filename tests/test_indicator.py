from indicator.indicator_engine import IndicatorEngine

from datetime import datetime, timedelta

engine = IndicatorEngine()

price = 24000

for i in range(60):

    candle = {

        "time": datetime.now()+timedelta(minutes=i),

        "open": price,

        "high": price+5,

        "low": price-3,

        "close": price+2,

        "volume":100

    }

    engine.add_candle(candle)

    price += 3

result = engine.calculate()

print(result)