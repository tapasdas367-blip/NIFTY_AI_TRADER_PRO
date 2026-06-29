import time

from engine.live_feed import LiveFeed

feed = LiveFeed()

prices = [
    24001,
    24003,
    24006,
    24010,
    24012,
    24009,
    24015,
    24020
]

for p in prices:

    feed.on_price(
        price=p,
        volume=100
    )

    time.sleep(1)