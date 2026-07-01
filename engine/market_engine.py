from config import TIMEFRAME

from data.tick_buffer import TickBuffer
from data.candle_builder import CandleBuilder

from engine.logger import get_logger


class MarketEngine:

    def __init__(self):

        self.logger = get_logger()

        self.tick_buffer = TickBuffer()

        # Timeframe comes from config.py
        self.candle_builder = CandleBuilder(
            timeframe_minutes=TIMEFRAME
        )

        self.completed_candles = []

        self.logger.info(
            f"Market Engine Started ({TIMEFRAME} Minute Candles)"
        )

    def on_tick(self, tick):

        if tick is None:
            return None

        price = tick["price"]
        volume = tick.get("volume", 0)

        self.tick_buffer.add_tick(tick)

        completed = self.candle_builder.update(
            price=price,
            volume=volume
        )

        current = self.candle_builder.get_current_candle()

        print("\n==============================")
        print("CURRENT CANDLE")
        print("==============================")
        print(current)

        if completed:

            self.completed_candles.append(completed)

            self.logger.info(
                f"Candle Closed : {completed}"
            )

            print("\n===================================")
            print("NEW CANDLE CLOSED")
            print("===================================")
            print(completed)

            print(f"\nStored Candles : {len(self.completed_candles)}")

            return completed

        return None

    def latest_tick(self):

        return self.tick_buffer.get_latest_tick()

    def current_candle(self):

        return self.candle_builder.get_current_candle()

    def candle_history(self):

        return self.completed_candles

    def last_candle(self):

        if not self.completed_candles:
            return None

        return self.completed_candles[-1]

    def candle_count(self):

        return len(self.completed_candles)

    def reset(self):

        self.completed_candles.clear()

        self.candle_builder.clear()

        self.logger.info("Market Engine Reset")