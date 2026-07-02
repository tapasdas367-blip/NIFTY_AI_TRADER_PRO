from datetime import datetime


class CandleBuilder:

    def __init__(self, timeframe_minutes=1):

        self.timeframe = timeframe_minutes

        self.current_candle = None

        self.current_bucket = None

    # ======================================================
    # Convert Tick Timestamp -> Candle Bucket
    # ======================================================

    def _get_bucket(self, timestamp_ms):

        dt = datetime.fromtimestamp(timestamp_ms / 1000)

        minute = (
            dt.minute // self.timeframe
        ) * self.timeframe

        bucket = dt.replace(
            minute=minute,
            second=0,
            microsecond=0
        )

        return bucket

    # ======================================================
    # Update From Live Tick
    # ======================================================

    def update(self, tick):

        if tick is None:
            return None

        price = float(tick["price"])

        volume = float(
            tick.get("volume", 0)
        )

        timestamp = int(
            tick["timestamp"]
        )

        bucket = self._get_bucket(timestamp)

        # ----------------------------------------
        # First Candle
        # ----------------------------------------

        if self.current_bucket is None:

            self.current_bucket = bucket

            self.current_candle = {

                "time": int(
                    bucket.timestamp() * 1000
                ),

                "open": price,

                "high": price,

                "low": price,

                "close": price,

                "volume": volume

            }

            return None

        # ----------------------------------------
        # New Candle
        # ----------------------------------------

        if bucket != self.current_bucket:

            finished = self.current_candle.copy()

            self.current_bucket = bucket

            self.current_candle = {

                "time": int(
                    bucket.timestamp() * 1000
                ),

                "open": price,

                "high": price,

                "low": price,

                "close": price,

                "volume": volume

            }

            return finished

        # ----------------------------------------
        # Same Candle
        # ----------------------------------------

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

    # ======================================================

    def get_current_candle(self):

        if self.current_candle is None:
            return None

        return self.current_candle.copy()

    # ======================================================

    def clear(self):

        self.current_bucket = None

        self.current_candle = None