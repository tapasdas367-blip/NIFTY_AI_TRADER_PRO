from broker.websocket_v3 import UpstoxWebSocketV3


class LiveFeed:

    def __init__(self, on_tick):

        self.ws = UpstoxWebSocketV3(on_tick)

    def start(self):

        print("\n" + "=" * 50)
        print("STARTING LIVE FEED")
        print("=" * 50)

        self.ws.connect()

    def stop(self):

        self.ws.stop()