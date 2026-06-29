from broker.live_feed import LiveFeed
from engine.market_engine import MarketEngine
import time

feed = LiveFeed()
engine = MarketEngine()

print("\nStarting Market Pipeline...\n")

prices = [
    24000,
    24002,
    24004,
    24006,
    24003,
    24010,
    24015,
    24012,
    24020,
    24018
]

for price in prices:

    feed.on_price(price, 100)

    tick = feed.get_tick()

    if tick:
        engine.on_tick(tick)

        print("\nCurrent Candle")
        print(engine.current_candle())

    time.sleep(0.3)

print("\nLatest Tick")
print(engine.latest_tick())

print("\nPipeline Finished")