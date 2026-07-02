import upstox_client

print("=" * 50)
print("UPSTOX SDK TEST")
print("=" * 50)

print("\nMarketDataStreamerV3 exists:")
print(hasattr(upstox_client, "MarketDataStreamerV3"))

print("\nMethods inside MarketDataStreamerV3:")

cls = upstox_client.MarketDataStreamerV3

for item in dir(cls):
    if not item.startswith("_"):
        print(item)