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

        finished = self.builder.update(feed)

        current = self.builder.get_current_candle()

        if current is None:
            return None

        current["price"] = float(feed["price"])
        current["instrument"] = feed["instrument"]

        if finished is not None:

            finished["price"] = float(feed["price"])
            finished["instrument"] = feed["instrument"]

            self.completed_candles.append(finished)

            self.logger.info(
                f"Completed Candle : {finished}"
            )

        return current

    # =====================================================

    def current_candle(self):

        return self.builder.get_current_candle()

    # =====================================================

    def candle_history(self):

        return self.completed_candles

    # =====================================================

    def last_candle(self):

        if len(self.completed_candles) == 0:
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