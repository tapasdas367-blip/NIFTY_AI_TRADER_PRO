```python
from engine.logger import get_logger
from data.candle_builder import CandleBuilder
from config import TIMEFRAME


class MarketEngine:

    def __init__(self):

        self.logger = get_logger()

        self.builder = CandleBuilder(
            timeframe_minutes=TIMEFRAME
        )

        self.completed_candles = []

        self.logger.info("Market Engine Started")

    # =====================================================
    # RECEIVE LIVE TICK
    # =====================================================

    def on_tick(self, feed):

        if feed is None:
            return None

        candle = self.builder.update(feed)

        if candle is None:
            return None

        candle["price"] = feed["price"]

        candle["instrument"] = feed["instrument"]

        self.completed_candles.append(candle)

        self.logger.info(f"New Candle : {candle}")

        print("\n" + "=" * 60)
        print("NEW COMPLETED CANDLE")
        print("=" * 60)
        print(candle)

        return candle

    # =====================================================

    def current_candle(self):

        return self.builder.get_current_candle()

    # =====================================================

    def candle_history(self):

        return self.completed_candles

    # =====================================================

    def last_candle(self):

        if not self.completed_candles:
            return None

        return self.completed_candles[-1]

    # =====================================================

    def candle_count(self):

        return len(self.completed_candles)

    # =====================================================

    def reset(self):

        self.completed_candles.clear()

        self.builder.clear()

        self.logger.info("Market Engine Reset")
```
