from datetime import datetime
from collections import deque


class CandleBuilder:

    def __init__(self, timeframe_minutes=15, max_candles=1000):

        self.timeframe = timeframe_minutes
        self.current_candle = None
        self.completed_candles = deque(maxlen=max_candles)

    def _bucket_time(self, dt):

        minute = (dt.minute // self.timeframe) * self.timeframe

        return dt.replace(
            minute=minute,
            second=0,
            microsecond=0
        )

    def update(self, price, volume=0, tick_time=None):

        if tick_time is None:
            tick_time = datetime.now()

        candle_time = self._bucket_time(tick_time)

        # First candle
        if self.current_candle is None:

            self.current_candle = {
                "time": candle_time,
                "open": price,
                "high": price,
                "low": price,
                "close": price,
                "volume": volume
            }

            return None

        # Candle finished
        if candle_time != self.current_candle["time"]:

            finished = self.current_candle

            self.completed_candles.append(finished)

            self.current_candle = {
                "time": candle_time,
                "open": price,
                "high": price,
                "low": price,
                "close": price,
                "volume": volume
            }

            return finished

        # Update current candle

        self.current_candle["high"] = max(
            self.current_candle["high"],
            price
        )

        self.current_candle["low"] = min(
            self.current_candle["low"],
            price
        )

        self.current_candle["close"] = price

        self.current_candle["volume"] += volume

        return None

    def get_current_candle(self):

        return self.current_candle

    def get_completed_candles(self):

        return list(self.completed_candles)

    def clear(self):

        self.current_candle = None
        self.completed_candles.clear()