from broker.websocket_v3 import MarketFeed
import time

feed = MarketFeed()

feed.connect()

print("Waiting for live market data...")

# Keep the program alive for 30 seconds
time.sleep(30)

print("Done.")