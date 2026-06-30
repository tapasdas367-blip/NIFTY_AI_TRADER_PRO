import os
import json
import time
import threading
import websocket

from dotenv import load_dotenv
import upstox_client

from broker.proto.market_data_pb2 import FeedResponse

load_dotenv()


class UpstoxWebSocketV3:

    def __init__(self, on_tick):

        self.on_tick = on_tick

        self.ws = None

        self.connected = False

        self.running = False

        configuration = upstox_client.Configuration()

        configuration.access_token = os.getenv(
            "UPSTOX_ACCESS_TOKEN"
        )

        api_client = upstox_client.ApiClient(
            configuration
        )

        self.api = upstox_client.WebsocketApi(
            api_client
        )

    def connect(self):

        print("=" * 50)
        print("Authorizing Upstox Market Feed...")
        print("=" * 50)

        try:

            response = (
                self.api.get_market_data_feed_authorize_v3()
            )

            url = (
                response.data.authorized_redirect_uri
            )

            print("Authorization Successful")

            self.running = True

            self.ws = websocket.WebSocketApp(

                url,

                on_open=self.on_open,

                on_message=self.on_message,

                on_error=self.on_error,

                on_close=self.on_close,

            )

            threading.Thread(

                target=self.ws.run_forever,

                daemon=True

            ).start()

        except Exception as e:

            print()

            print("Connection Failed")

            print(e)
    def on_open(self, ws):

        print()
        print("=" * 50)
        print("WebSocket Connected")
        print("=" * 50)

        self.connected = True

        subscribe = {

            "guid": "NIFTY_AI_TRADER",

            "method": "sub",

            "data": {

                "mode": "ltpc",

                "instrumentKeys": [

                    "NSE_INDEX|Nifty 50"

                ]

            }

        }

        try:

            ws.send(json.dumps(subscribe))

            print()
            print("Subscribed Successfully")

        except Exception as e:

            print()
            print("Subscription Failed")
            print(e)

    def on_message(self, ws, message):

        try:

            feed = FeedResponse()

            feed.ParseFromString(message)

            if not feed.feeds:

                return

            for instrument_key in feed.feeds:

                feed_data = feed.feeds[instrument_key]

                if not feed_data.HasField("ltpc"):

                    continue

                ltpc = feed_data.ltpc

                price = float(ltpc.ltp)

                volume = int(ltpc.ltq)

                timestamp = int(ltpc.ltt)

                print()
                print("=" * 50)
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

            print()
            print("Message Parse Error")
            print(e)
    def on_error(self, ws, error):

        print()
        print("=" * 50)
        print("WEBSOCKET ERROR")
        print("=" * 50)
        print(error)

    def on_close(self, ws, close_status_code, close_msg):

        self.connected = False

        print()
        print("=" * 50)
        print("WEBSOCKET CLOSED")
        print("=" * 50)
        print("Status :", close_status_code)
        print("Reason :", close_msg)

        if self.running:

            print()
            print("Reconnecting in 5 seconds...")

            time.sleep(5)

            try:

                self.connect()

            except Exception as e:

                print("Reconnect Failed")
                print(e)

    def stop(self):

        self.running = False

        self.connected = False

        try:

            if self.ws is not None:

                self.ws.close()

        except Exception:

            pass

        print()
        print("=" * 50)
        print("WebSocket Stopped")
        print("=" * 50)