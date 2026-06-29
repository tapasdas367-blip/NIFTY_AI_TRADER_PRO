import time
from broker.websocket_v3 import MarketFeed

feed = MarketFeed()

feed.connect()

while True:
    time.sleep(1)