import time

from engine.market_engine import MarketEngine

engine = MarketEngine()

prices = [
    24000,
    24003,
    24005,
    23998,
    24010,
    24015,
    24012,
    24020
]

for p in prices:

    engine.on_tick(
        price=p,
        volume=100
    )

    time.sleep(1)

print("\nLatest Tick")
print(engine.latest_tick())

print("\nCurrent Candle")
print(engine.current_candle())