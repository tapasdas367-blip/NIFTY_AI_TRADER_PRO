from broker.live_feed import LiveFeed
from engine.market_engine import MarketEngine
from indicator.indicator_engine import IndicatorEngine
from engine.trade_engine import TradeEngine

market = MarketEngine()
indicator = IndicatorEngine()
trade = TradeEngine()


def on_tick(price, volume=0, timestamp=None):

    tick = {
        "price": price,
        "volume": volume,
        "timestamp": timestamp
    }

    completed_candle = market.on_tick(tick)

    if completed_candle is None:
        return

    print("\n====================================")
    print("NEW CANDLE CLOSED")
    print("====================================")
    print(completed_candle)

    indicator.add_candle(completed_candle)

    values = indicator.calculate()

    if values is None:
        print("\nWaiting for enough candles...")
        return

    print("\n====================================")
    print("INDICATORS")
    print("====================================")
    print(values)

    trade.process(values)


if __name__ == "__main__":

    print("=" * 40)
    print("      NIFTY AI TRADER PRO")
    print("=" * 40)

    feed = LiveFeed(on_tick)

    feed.start()

    while True:
        pass