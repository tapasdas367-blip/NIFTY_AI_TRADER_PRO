import os
import json
import threading
import time
import websocket

from dotenv import load_dotenv
import upstox_client

from broker.proto.market_data_pb2 import FeedResponse

load_dotenv()


class UpstoxWebSocketV3:

    def __init__(self, on_tick):

        self.on_tick = on_tick

        configuration = upstox_client.Configuration()
        configuration.access_token = os.getenv("UPSTOX_ACCESS_TOKEN")

        api_client = upstox_client.ApiClient(configuration)

        self.api = upstox_client.WebsocketApi(api_client)

        self.ws = None

    def connect(self):

        print("=" * 40)
        print("Authorizing Upstox Market Feed...")
        print("=" * 40)

        response = self.api.get_market_data_feed_authorize_v3()

        url = response.data.authorized_redirect_uri

        print("Connected URL Received")

        self.ws = websocket.WebSocketApp(
            url,
            on_open=self.on_open,
            on_message=self.on_message,
            on_error=self.on_error,
            on_close=self.on_close
        )

        threading.Thread(
            target=self.ws.run_forever,
            daemon=True
        ).start()