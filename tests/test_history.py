from broker.upstox_client import UpstoxBroker

broker = UpstoxBroker()

data = broker.get_intraday_1min("NSE_INDEX|Nifty 50")

print(type(data))
print(data)