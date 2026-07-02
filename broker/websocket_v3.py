import os
from dotenv import load_dotenv
import upstox_client

load_dotenv()


class UpstoxWebSocketV3:

    def __init__(self, on_tick):

        self.on_tick = on_tick

        self.connected = False
        self.running = False

        configuration = upstox_client.Configuration()
        configuration.access_token = os.getenv("UPSTOX_ACCESS_TOKEN")

        self.api_client = upstox_client.ApiClient(configuration)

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

                ["NSE_INDEX|Nifty 50"],

                "full"

            )

            self.streamer.on("open", self.on_open)
            self.streamer.on("close", self.on_close)
            self.streamer.on("error", self.on_error)
            self.streamer.on("message", self.on_message)

            self.running = True

            self.streamer.connect()

        except Exception as e:

            print("\nSTREAM START FAILED")
            print(e)

    # ======================================================
    # EVENTS
    # ======================================================

    def on_open(self):

        self.connected = True

        print("\n" + "=" * 60)
        print("CONNECTED TO UPSTOX")
        print("=" * 60)

    def on_close(self):

        self.connected = False

        print("\n" + "=" * 60)
        print("CONNECTION CLOSED")
        print("=" * 60)

    def on_error(self, error):

        print("\n" + "=" * 60)
        print("WEBSOCKET ERROR")
        print("=" * 60)

        print(error)

    def on_message(self, message):

        try:

            self.handle_message(message)

        except Exception as e:

            print("\nMESSAGE ERROR")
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

                full_feed = feed.get("fullFeed", {})

                index_feed = full_feed.get("indexFF", {})

                ltpc = index_feed.get("ltpc", {})

                market_ohlc = index_feed.get("marketOHLC", {})

                candles = market_ohlc.get("ohlc", [])

                latest_i1 = None

                for candle in candles:

                    if candle.get("interval") == "I1":

                        latest_i1 = candle

                        break

                feed_data = {

                    "instrument": instrument,

                    "price": float(ltpc.get("ltp", 0)),

                    "volume": 0,

                    "timestamp": int(ltpc.get("ltt", 0)),

                    "previous_close": float(ltpc.get("cp", 0)),

                    "ohlc": latest_i1,

                    "raw": message

                }

                print("\n" + "=" * 60)
                print("LIVE DATA")
                print("=" * 60)
                print(feed_data)

                self.on_tick(feed_data)

            except Exception as e:

                print("\nHANDLE MESSAGE ERROR")
                print(e)

    # ======================================================
    # STOP
    # ======================================================

    def stop(self):

        self.running = False

        self.connected = False

        try:

            if self.streamer:

                self.streamer.disconnect()

        except Exception as e:

            print(e)

    # ======================================================
    # STATUS
    # ======================================================

    def is_connected(self):

        return self.connected

    def is_running(self):

        return self.running