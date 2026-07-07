from datetime import datetime


class CandleBuilder:
    """
    Builds 1-minute OHLC candles from live ticks.
    """

    def __init__(self):

        self.current_minute = None

        self.current_candle = None

        self.completed_candle = None

    # =====================================================
    # ADD TICK
    # =====================================================

    def add_tick(self, price, timestamp):

        if timestamp is None:
            timestamp = datetime.now()

        if isinstance(timestamp, str):

            try:

                timestamp = datetime.fromisoformat(
                    timestamp.replace("Z", "")
                )

            except Exception:

                timestamp = datetime.now()

        minute = timestamp.replace(
            second=0,
            microsecond=0
        )

        # -----------------------------------
        # First tick
        # -----------------------------------

        if self.current_candle is None:

            self.current_minute = minute

            self.current_candle = {

                "time": minute.strftime("%Y-%m-%d %H:%M:%S"),

                "open": price,

                "high": price,

                "low": price,

                "close": price,

                "volume": 1

            }

            return

        # -----------------------------------
        # Same minute
        # -----------------------------------

        if minute == self.current_minute:

            self.current_candle["high"] = max(

                self.current_candle["high"],

                price

            )

            self.current_candle["low"] = min(

                self.current_candle["low"],

                price

            )

            self.current_candle["close"] = price

            self.current_candle["volume"] += 1

            return

        # -----------------------------------
        # Minute changed
        # -----------------------------------

        self.completed_candle = self.current_candle.copy()

        self.current_minute = minute

        self.current_candle = {

            "time": minute.strftime("%Y-%m-%d %H:%M:%S"),

            "open": price,

            "high": price,

            "low": price,

            "close": price,

            "volume": 1

        }

    # =====================================================
    # GET COMPLETED CANDLE
    # =====================================================

    def get_completed_candle(self):

        if self.completed_candle is None:

            return None

        candle = self.completed_candle.copy()

        self.completed_candle = None

        return candle

    # =====================================================
    # CURRENT CANDLE
    # =====================================================

    def get_current_candle(self):

        if self.current_candle is None:

            return None

        return self.current_candle.copy()