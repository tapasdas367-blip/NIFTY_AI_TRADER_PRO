import threading
import time
from datetime import datetime

from broker.websocket_v3 import UpstoxWebSocketV3
from broker.upstox_client import UpstoxBroker
from config.trading_config import TradingConfig
from engine.candle_builder import CandleBuilder


class LiveFeed:
    """
    Unified market data adapter.

    Provides:
        connect()
        disconnect()
        load_historical_data()
        get_ltp()
        get_latest_candle()
    """

    def __init__(self):

        self.rest = UpstoxBroker()

        self.ws = UpstoxWebSocketV3(self._on_tick)

        self.instrument = TradingConfig.INSTRUMENT

        self.connected = False

        self.running = False

        self.latest_price = None

        self.latest_candle = None

        self.pending_candle = None

        self.last_candle_time = None

        self.lock = threading.Lock()

        self.candle_builder = CandleBuilder()

    # =====================================================
    # CONNECT
    # =====================================================

    def connect(self):

        if self.running:
            return

        self.running = True

        thread = threading.Thread(
            target=self.ws.connect,
            daemon=True
        )

        thread.start()

        timeout = 10

        while timeout > 0:

            if self.ws.is_connected():

                self.connected = True
                break

            timeout -= 1
            time.sleep(1)

    # =====================================================
    # DISCONNECT
    # =====================================================

    def disconnect(self):

        self.running = False

        self.connected = False

        try:

            self.ws.stop()

        except Exception:
            pass

    # =====================================================
    # LOAD HISTORICAL DATA
    # =====================================================

    def load_historical_data(self):

        history = self.rest.get_intraday_1min(
            self.instrument
        )

        if history is None:
            return []

        data = history.get("data", {})

        if isinstance(data, dict):
            candles_data = data.get("candles", [])
        elif isinstance(data, list):
            candles_data = data
        else:
            candles_data = []

        candles = []

        for row in reversed(candles_data):

            try:

                candle = {
                    "time": row[0],
                    "open": float(row[1]),
                    "high": float(row[2]),
                    "low": float(row[3]),
                    "close": float(row[4]),
                    "volume": float(row[5]) if len(row) > 5 else 0
                }

                candles.append(candle)

            except Exception as e:
                print("History Parse Error:", e)

        print(f"Loaded {len(candles)} historical candles")

        return candles
    # =====================================================
    # LIVE TICK CALLBACK
    # =====================================================

    def _on_tick(self, feed_data):

        with self.lock:

            try:

                self.latest_price = float(
                    feed_data.get("price", 0)
                )

                # -------------------------------------
                # Build 1-minute candle from live ticks
                # -------------------------------------

                tick_time = datetime.now()

                try:

                    tick_timestamp = feed_data.get("timestamp")

                    if tick_timestamp:

                        tick_time = datetime.fromtimestamp(
                            int(tick_timestamp) / 1000
                        )

                except Exception:
                    pass

                self.candle_builder.add_tick(
                    self.latest_price,
                    tick_time
                )

                ohlc = feed_data.get("ohlc")

                if not ohlc:
                    return

                candle = {
                    "time": (
                        ohlc.get("ts")
                        or ohlc.get("time")
                        or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                    ),
                    "open": float(ohlc.get("open", self.latest_price)),
                    "high": float(ohlc.get("high", self.latest_price)),
                    "low": float(ohlc.get("low", self.latest_price)),
                    "close": float(ohlc.get("close", self.latest_price)),
                    "volume": float(ohlc.get("volume", 0))
                }

                current_time = candle["time"]

                if self.pending_candle is None:
                    self.pending_candle = candle
                    self.last_candle_time = current_time
                    return

                if current_time == self.last_candle_time:
                    self.pending_candle = candle
                    return

                self.latest_candle = self.pending_candle
                self.pending_candle = candle
                self.last_candle_time = current_time

            except Exception as e:
                print("LIVE FEED CALLBACK ERROR:", e)

    # =====================================================
    # GET LAST TRADED PRICE
    # =====================================================

    def get_ltp(self):

        with self.lock:

            if self.latest_price is not None:
                return self.latest_price

        try:

            price = self.rest.get_ltp(
                self.instrument
            )

            if price is not None:

                with self.lock:
                    self.latest_price = float(price)

                return float(price)

        except Exception as e:

            print("GET LTP ERROR:", e)

        return None

    # =====================================================
    # GET NEW COMPLETED CANDLE
    # =====================================================
    # =====================================================

    def get_latest_candle(self):

        # First use Candle Builder
        candle = self.candle_builder.get_completed_candle()

        if candle is not None:
            return candle

        # Fallback to websocket candle
        with self.lock:

            if self.latest_candle is None:
                return None

            candle = self.latest_candle

            self.latest_candle = None

            return candle
    # =====================================================
    # STATUS
    # =====================================================

    def is_connected(self):

        return self.connected

    def is_running(self):

        return self.running

    # =====================================================
    # WAIT FOR CONNECTION
    # =====================================================

    def wait_until_connected(self, timeout=15):

        start = time.time()

        while time.time() - start < timeout:

            if self.is_connected():

                return True

            time.sleep(0.5)

        return False

    # =====================================================
    # GET PENDING CANDLE
    # =====================================================

    def get_pending_candle(self):

        with self.lock:

            return self.pending_candle.copy() if self.pending_candle else None

    # =====================================================
    # GET CONNECTION INFO
    # =====================================================

    def get_status(self):

        return {
            "connected": self.connected,
            "running": self.running,
            "latest_price": self.latest_price,
            "last_candle_time": self.last_candle_time
        }

    # =====================================================
    # CLEANUP
    # =====================================================

    def __del__(self):

        try:

            self.disconnect()

        except Exception:

            pass