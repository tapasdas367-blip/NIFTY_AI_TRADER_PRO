from data.tick_buffer import TickBuffer
from data.candle_builder import CandleBuilder
from engine.logger import get_logger


class MarketEngine:

    def __init__(self):

        self.logger = get_logger()

        self.tick_buffer = TickBuffer()

        self.candle_builder = CandleBuilder()

        self.logger.info("Market Engine Started")

    def on_tick(self, tick):

        if tick is None:
            return None

        price = tick["price"]
        volume = tick.get("volume", 0)

        # Store Tick
        self.tick_buffer.add_tick(tick)

        # Update Candle
        completed = self.candle_builder.update(
            price,
            volume
        )

        # Show Current Candle
        print("\nCurrent Candle")
        print(self.candle_builder.get_current_candle())

        # Completed Candle
        if completed:

            self.logger.info(
                f"Candle Closed : {completed}"
            )

            print("\nCompleted Candle")
            print(completed)

            # IMPORTANT: Return completed candle
            return completed

        return None

    def latest_tick(self):

        return self.tick_buffer.get_latest_tick()

    def current_candle(self):

        return self.candle_builder.get_current_candle()