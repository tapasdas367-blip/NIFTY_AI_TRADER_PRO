from broker.upstox_client import UpstoxBroker

broker = UpstoxBroker()

data = broker.get_15min_candles()

print(type(data))
print(data)