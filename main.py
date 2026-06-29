import time

from broker.live_feed import LiveFeed
from engine.trade_engine import TradeEngine

trade_engine = TradeEngine()


def on_tick(price, volume=0, timestamp=None):
    """
    Receives every live tick from Upstox.
    """
    trade_engine.on_tick(
        price,
        volume,
        timestamp
    )


def main():

    print("=" * 45)
    print("        NIFTY AI TRADER PRO")
    print("=" * 45)

    feed = LiveFeed(on_tick)

    print("\nStarting Live Feed...\n")

    feed.start()

    while True:
        time.sleep(1)


if __name__ == "__main__":
    main()