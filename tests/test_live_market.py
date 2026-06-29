import time

from broker.websocket_v3 import MarketFeed

feed = MarketFeed()

feed.connect()

print("Waiting for Live Market Data...")

while True:
    time.sleep(1)