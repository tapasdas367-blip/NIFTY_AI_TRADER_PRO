from broker.websocket_v3 import UpstoxWebSocketV3


class LiveFeed:

    def __init__(self, on_tick):
        """
        on_tick callback receives a dictionary:
        {
            "instrument": "...",
            "price": ...,
            "timestamp": ...,
            "ohlc": {...},
            "raw": {...}
        }
        """
        self.on_tick = on_tick
        self.ws = UpstoxWebSocketV3(self._handle_feed)

    def _handle_feed(self, feed_data):
        """
        Receives parsed data from websocket
        """
        self.on_tick(feed_data)

    def start(self):

        print("\n" + "=" * 60)
        print("STARTING LIVE FEED")
        print("=" * 60)

        self.ws.connect()

    def stop(self):

        self.ws.stop()