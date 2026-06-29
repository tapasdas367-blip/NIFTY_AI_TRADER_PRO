from broker.live_feed import LiveFeed

feed = LiveFeed()

feed.on_price(24000, 100)
feed.on_price(24005, 120)
feed.on_price(24010, 150)

print("Queue Size:", feed.size())

while True:

    tick = feed.get_tick()

    if tick is None:
        break

    print(tick)

print("Queue Size:", feed.size())