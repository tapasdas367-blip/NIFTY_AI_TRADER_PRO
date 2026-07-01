import os
import time
from dotenv import load_dotenv

import upstox_client

load_dotenv()


class UpstoxWebSocketV3:

    def __init__(self, on_tick):

        self.on_tick = on_tick

        self.streamer = None

        self.connected = False

        self.running = False

        configuration = upstox_client.Configuration()
        configuration.access_token = os.getenv("UPSTOX_ACCESS_TOKEN")

        self.api_client = upstox_client.ApiClient(configuration)

    # ======================================================
    # EVENT HANDLERS
    # ======================================================

    def on_open(self):

        print("\n" + "=" * 50)
        print("CONNECTED TO UPSTOX")
        print("=" * 50)

        self.connected = True

    def on_close(self):

        print("\n" + "=" * 50)
        print("CONNECTION CLOSED")
        print("=" * 50)

        self.connected = False

    def on_error(self, error):

        print("\n" + "=" * 50)
        print("STREAM ERROR")
        print("=" * 50)
        print(error)

    def on_message(self, message):

        try:

            self.handle_tick(message)

        except Exception as e:

            print("Message Error:", e)
    # ======================================================
    # CONNECT
    # ======================================================

    def connect(self):

        print("\n" + "=" * 50)
        print("STARTING MARKET DATA STREAMER V3")
        print("=" * 50)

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

            print("\nWaiting for live ticks...")

        except Exception as e:

            print("\nFAILED TO START STREAM")

            print(e)
    # ======================================================
    # STOP
    # ======================================================

    def stop(self):

        self.running = False
        self.connected = False

        try:
            if self.streamer is not None:
                self.streamer.disconnect()
        except Exception as e:
            print("Disconnect Error:", e)

        print("\n" + "=" * 50)
        print("MARKET STREAM STOPPED")
        print("=" * 50)

        # ======================================================
    # PARSE TICK
    # ======================================================

    def handle_tick(self, message):

        print("\nRAW MESSAGE")
        print(message)

        try:

            if not isinstance(message, dict):
                return

            feeds = message.get("feeds", {})

            for instrument_key, feed in feeds.items():

                ltpc = feed.get("ltpc")

                if not ltpc:
                    continue

                price = float(ltpc.get("ltp", 0))
                volume = int(ltpc.get("ltq", 0))
                timestamp = int(ltpc.get("ltt", 0))

                print("\n" + "=" * 50)
                print("LIVE TICK")
                print("=" * 50)
                print("Instrument :", instrument_key)
                print("Price      :", price)
                print("Volume     :", volume)
                print("Timestamp  :", timestamp)

                self.on_tick(
                    price,
                    volume,
                    timestamp
                )

        except Exception as e:
            print("Tick Parse Error:", e)