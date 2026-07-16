import os
import time

from dotenv import load_dotenv
import upstox_client

from config.trading_config import TradingConfig

load_dotenv()


class UpstoxWebSocketV3:

    # ======================================================
    # INIT
    # ======================================================

    def __init__(self, on_tick):

        self.on_tick = on_tick

        self.connected = False
        self.running = False

        # Prevent duplicate candle processing
        self.last_candle_ts = None

        # Heartbeat timestamp
        self.last_tick_time = None

        configuration = upstox_client.Configuration()

        token = os.getenv("UPSTOX_ACCESS_TOKEN")

        if not token:
            raise Exception(
                "UPSTOX_ACCESS_TOKEN not found in .env"
            )

        configuration.access_token = token

        self.api_client = upstox_client.ApiClient(
            configuration
        )

        self.streamer = None
    # ======================================================
    # CONNECT
    # ======================================================

    def connect(self):

        print("\n" + "=" * 60)
        print("STARTING UPSTOX MARKET DATA STREAM")
        print("=" * 60)

        try:

            self.streamer = upstox_client.MarketDataStreamerV3(

                self.api_client,

                [
                    TradingConfig.INSTRUMENT
                ],

                "full"

            )

            self.streamer.on(
                "open",
                self.on_open
            )

            self.streamer.on(
                "close",
                self.on_close
            )

            self.streamer.on(
                "error",
                self.on_error
            )

            self.streamer.on(
                "message",
                self.on_message
            )

            self.running = True

            self.streamer.connect()

        except Exception as e:

            print("\nSTREAM START FAILED")

            if TradingConfig.DEBUG:
                print(e)

    # ======================================================
    # EVENTS
    # ======================================================

    def on_open(self):

        self.connected = True

        print("\n" + "=" * 60)
        print("CONNECTED TO UPSTOX")
        print("=" * 60)

    def on_close(self, *args):

        self.connected = False

        print("\n" + "=" * 60)
        print("CONNECTION CLOSED")
        print("=" * 60)

        if TradingConfig.AUTO_RECONNECT and self.running:

            print("Reconnecting in 5 seconds...")

            time.sleep(5)

            try:

                self.connect()

            except Exception as e:

                if TradingConfig.DEBUG:
                    print(e)

    def on_error(self, error):

        print("\n" + "=" * 60)
        print("WEBSOCKET ERROR")
        print("=" * 60)

        if TradingConfig.DEBUG:
            print(error)

    def on_message(self, message):

        try:

            self.handle_message(message)

        except Exception as e:

            print("\nMESSAGE ERROR")

            if TradingConfig.DEBUG:
                print(e)
    # ======================================================
    # HANDLE MESSAGE
    # ======================================================

    def handle_message(self, message):

        if not isinstance(message, dict):
            return

        if "feeds" not in message:
            return

        feeds = message.get("feeds", {})

        for instrument, feed in feeds.items():

            try:

                full_feed = feed.get(
                    "fullFeed",
                    {}
                )

                index_feed = full_feed.get(
                    "indexFF",
                    {}
                )

                ltpc = index_feed.get(
                    "ltpc",
                    {}
                )

                market_ohlc = index_feed.get(
                    "marketOHLC",
                    {}
                )

                candles = market_ohlc.get(
                    "ohlc",
                    []
                )

                latest_i1 = None

                for candle in candles:

                    if candle.get("interval") == "I1":
                        latest_i1 = candle
                        break

                # -----------------------------
                # Live Price
                # -----------------------------
                price = float(
                    ltpc.get("ltp") or 0
                )

                if price <= 0:
                    continue

                # -----------------------------
                # Timestamp
                # -----------------------------
                timestamp = (
                    ltpc.get("ltt")
                    or (
                        latest_i1.get("ts")
                        if latest_i1 else None
                    )
                )

                if timestamp is None:
                    continue

                # -----------------------------
                # OHLC
                # -----------------------------
                ohlc = {}

                if latest_i1:

                    candle_ts = latest_i1.get("ts")

                    # Ignore duplicate completed candle
                    if candle_ts == self.last_candle_ts:
                        continue

                    self.last_candle_ts = candle_ts

                    ohlc = {

                        "ts": candle_ts,

                        "open": latest_i1.get("open"),

                        "high": latest_i1.get("high"),

                        "low": latest_i1.get("low"),

                        "close": latest_i1.get("close"),

                        "volume": latest_i1.get(
                            "volume",
                            0
                        )

                    }

                # -----------------------------
                # Final Feed
                # -----------------------------
                feed_data = {

                    "instrument": instrument,

                    "price": price,

                    "timestamp": timestamp,

                    "ohlc": ohlc,

                    "raw": message

                }

                if TradingConfig.DEBUG:

                    print("\n================ LIVE DATA ================")

                    print(feed_data)

                    print(
                        "WS:",
                        feed_data["price"],
                        feed_data["timestamp"],
                        feed_data["ohlc"]
                    )

                    print("===========================================\n")

                self.last_tick_time = time.time()

                self.on_tick(feed_data)

            except Exception as e:

                print("\nHANDLE MESSAGE ERROR")

                if TradingConfig.DEBUG:
                    print(e)
    # ======================================================
    # STOP
    # ======================================================

    def stop(self):

        print("\nStopping WebSocket...")

        self.running = False
        self.connected = False

        try:

            if self.streamer:

                self.streamer.disconnect()

                print("WebSocket disconnected.")

        except Exception as e:

            if TradingConfig.DEBUG:
                print(e)

    # ======================================================
    # STATUS
    # ======================================================

    def is_connected(self):

        return self.connected

    def is_running(self):

        return self.running

    def get_last_tick_time(self):

        """
        Returns the UNIX timestamp of the most recent tick.
        Used by the watchdog to detect stale connections.
        """

        return self.last_tick_time

    def is_alive(self, timeout=60):

        """
        Returns True if ticks have been received within
        the specified timeout (seconds).
        """

        if self.last_tick_time is None:
            return False

        return (time.time() - self.last_tick_time) < timeout