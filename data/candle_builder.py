from datetime import datetime


class CandleBuilder:

    def __init__(self):

        self.current_candle = None

    def update(self, price, volume=0):

        now = datetime.now()

        # Round time to current minute
        candle_time = now.replace(second=0, microsecond=0)

        # Create first candle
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

        # New minute → close previous candle
        if candle_time != self.current_candle["time"]:

            completed = self.current_candle

            self.current_candle = {
                "time": candle_time,
                "open": price,
                "high": price,
                "low": price,
                "close": price,
                "volume": volume
            }

            return completed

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