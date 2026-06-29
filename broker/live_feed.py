from broker.websocket_v3 import UpstoxWebSocketV3


class LiveFeed:

    def __init__(self, on_tick):

        self.on_tick = on_tick

        self.ws = UpstoxWebSocketV3(
            on_tick=self.handle_tick
        )

    def handle_tick(self, tick):

        self.on_tick(tick)

    def start(self):

        print("\nStarting Live Feed...")

        self.ws.connect()