from datetime import datetime
from threading import Lock


class CandleBuilder:
    """
    Builds reliable 1-minute OHLC candles from live ticks.
    Production version with duplicate protection.
    """

    def __init__(self):

        # Thread safety
        self.lock = Lock()

        # Current candle
        self.current_minute = None
        self.current_candle = None

        # Last completed candle
        self.completed_candle = None

        # Prevent duplicate minute processing
        self.last_completed_minute = None

        # Statistics
        self.total_ticks = 0
        self.total_candles = 0
    # =====================================================
    # ADD TICK
    # =====================================================

    def add_tick(self, price, timestamp):

        with self.lock:

            # -----------------------------
            # Validate Price
            # -----------------------------
            try:
                price = float(price)
            except Exception:
                return

            if price <= 0:
                return

            self.total_ticks += 1

            # -----------------------------
            # Timestamp
            # -----------------------------
            if timestamp is None:
                timestamp = datetime.now()

            elif isinstance(timestamp, str):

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

            # -----------------------------
            # First Tick
            # -----------------------------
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

            # -----------------------------
            # Same Minute
            # -----------------------------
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

            # -----------------------------
            # Duplicate Minute Protection
            # -----------------------------
            if self.last_completed_minute == self.current_minute:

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

            # -----------------------------
            # Complete Previous Candle
            # -----------------------------
            self.completed_candle = self.current_candle.copy()

            self.last_completed_minute = self.current_minute

            self.total_candles += 1

            # -----------------------------
            # Start New Candle
            # -----------------------------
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

        with self.lock:

            if self.completed_candle is None:
                return None

            candle = self.completed_candle.copy()

            self.completed_candle = None

            return candle

    # =====================================================
    # CURRENT CANDLE
    # =====================================================

    def get_current_candle(self):

        with self.lock:

            if self.current_candle is None:
                return None

            return self.current_candle.copy()

    # =====================================================
    # STATUS
    # =====================================================

    def has_completed_candle(self):

        with self.lock:

            return self.completed_candle is not None

    def get_total_ticks(self):

        with self.lock:

            return self.total_ticks

    def get_total_candles(self):

        with self.lock:

            return self.total_candles
    # =====================================================
    # RESET
    # =====================================================

    def reset(self):

        with self.lock:

            self.current_minute = None
            self.current_candle = None
            self.completed_candle = None
            self.last_completed_minute = None

            self.total_ticks = 0
            self.total_candles = 0

    # =====================================================
    # DEBUG
    # =====================================================

    def get_statistics(self):

        with self.lock:

            return {

                "current_minute": (
                    self.current_minute.strftime("%Y-%m-%d %H:%M:%S")
                    if self.current_minute else None
                ),

                "total_ticks": self.total_ticks,

                "total_candles": self.total_candles,

                "has_current_candle": self.current_candle is not None,

                "has_completed_candle": self.completed_candle is not None

            }