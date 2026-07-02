```python
from broker.live_feed import LiveFeed
from engine.market_engine import MarketEngine
from indicator.indicator_engine import IndicatorEngine
from engine.trade_engine import TradeEngine
from data.history_loader import HistoryLoader

market = MarketEngine()
indicator = IndicatorEngine()
trade = TradeEngine()
history = HistoryLoader()


# ==========================================================
# LOAD HISTORICAL DATA
# ==========================================================

print("=" * 60)
print("          NIFTY AI TRADER PRO")
print("=" * 60)

print("\n" + "=" * 60)
print("LOADING HISTORICAL CANDLES")
print("=" * 60)

df = history.load_today_1min("NSE_INDEX|Nifty 50")

if not df.empty:

    for _, row in df.iterrows():

        indicator.add_candle({

            "time": row["time"],

            "open": row["open"],

            "high": row["high"],

            "low": row["low"],

            "close": row["close"],

            "volume": row["volume"]

        })

    print(f"Loaded {indicator.candle_count()} historical candles.")

else:

    print("No historical candles loaded.")


# ==========================================================
# LIVE TICK CALLBACK
# ==========================================================

def on_tick(feed):

    if feed is None:
        return

    candle = market.on_tick(feed)

    if candle is None:
        return

    print("\n" + "=" * 60)
    print("NEW CANDLE")
    print("=" * 60)
    print(candle)

    indicator.add_candle(candle)

    values = indicator.calculate()

    if values is None:

        print("\nWaiting for enough candles...")

        return

    print("\n" + "=" * 60)
    print("INDICATORS")
    print("=" * 60)
    print(values)

    trade.process(values)


# ==========================================================
# START LIVE FEED
# ==========================================================

print("\n" + "=" * 60)
print("STARTING LIVE FEED")
print("=" * 60)

feed = LiveFeed(on_tick)

feed.start()

try:

    while True:
        pass

except KeyboardInterrupt:

    print("\nStopping...")

    feed.stop()
```
