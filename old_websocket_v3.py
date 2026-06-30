import os
import json
import websocket
import threading
from dotenv import load_dotenv
import upstox_client

load_dotenv()


class MarketFeed:

    def __init__(self):

        configuration = upstox_client.Configuration()
        configuration.access_token = os.getenv("UPSTOX_ACCESS_TOKEN")

        api_client = upstox_client.ApiClient(configuration)

        self.api = upstox_client.WebsocketApi(api_client)

        self.ws = None

    def connect(self):

        try:

            print("Authorizing V3 Feed...")

            response = self.api.get_market_data_feed_authorize_v3()

            print(response)

            url = response.data.authorized_redirect_uri

            print("Connecting...")
            print(url)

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

            print("Connection Error:", e)

    def on_open(self, ws):

        print("CONNECTED")

        subscribe = {
            "guid": "chatgpt",
            "method": "sub",
            "data": {
                "mode": "ltpc",
                "instrumentKeys": [
                    "NSE_INDEX|Nifty 50"
                ]
            }
        }

        ws.send(json.dumps(subscribe))

    def on_message(self, ws, message):

        print(message)

    def on_error(self, ws, error):

        print("ERROR:", error)

    def on_close(self, ws, close_status_code, close_msg):

        print("CLOSED")