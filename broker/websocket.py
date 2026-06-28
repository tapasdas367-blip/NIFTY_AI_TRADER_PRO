import websocket
import threading
import json


class LiveFeed:

    def __init__(self):

        self.price = None

        self.ws = None

    def on_message(self, ws, message):

        print(message)

    def on_error(self, ws, error):

        print("WebSocket Error:", error)

    def on_close(self, ws, close_status_code, close_msg):

        print("Disconnected")

    def on_open(self, ws):

        print("Connected")

        subscribe = {
            "guid": "nifty_ai",
            "method": "sub",
            "data": {
                "mode": "ltp",
                "instrumentKeys": [
                    "NSE_INDEX|Nifty 50"
                ]
            }
        }

        ws.send(json.dumps(subscribe))

    def connect(self, url):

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