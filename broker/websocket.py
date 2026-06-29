import os
import json
import threading
import websocket

from dotenv import load_dotenv
import upstox_client

from broker.proto import market_data_pb2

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

            websocket.enableTrace(False)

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

        try:

            feed = market_data_pb2.FeedResponse()
            feed.ParseFromString(message)

            print("\n" + "=" * 60)
            print("Feed Type :", feed.type)
            print("Timestamp :", feed.currentTs)

            if len(feed.feeds) == 0:
                print("No market feed received.")
                return

            for instrument, data in feed.feeds.items():

                print("\nInstrument :", instrument)

                # LTPC Mode
                if data.HasField("ltpc"):

                    print("Mode : LTPC")
                    print("LTP  :", data.ltpc.ltp)
                    print("LTT  :", data.ltpc.ltt)
                    print("LTQ  :", data.ltpc.ltq)
                    print("CP   :", data.ltpc.cp)

                # FULL FEED
                elif data.HasField("fullFeed"):

                    ff = data.fullFeed

                    if ff.HasField("indexFF"):

                        print("Mode : INDEX FULL")
                        print("LTP  :", ff.indexFF.ltpc.ltp)
                        print("LTT  :", ff.indexFF.ltpc.ltt)
                        print("LTQ  :", ff.indexFF.ltpc.ltq)

                    elif ff.HasField("marketFF"):

                        print("Mode : MARKET FULL")
                        print("LTP  :", ff.marketFF.ltpc.ltp)
                        print("LTT  :", ff.marketFF.ltpc.ltt)
                        print("LTQ  :", ff.marketFF.ltpc.ltq)

                elif data.HasField("firstLevelWithGreeks"):

                    fg = data.firstLevelWithGreeks

                    print("Mode : FIRST LEVEL")
                    print("LTP  :", fg.ltpc.ltp)

        except Exception as e:

            print("Decode Error:", e)

    def on_error(self, ws, error):

        print("ERROR :", error)

    def on_close(self, ws, close_status_code, close_msg):

        print("CLOSED")