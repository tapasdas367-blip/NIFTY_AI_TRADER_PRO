from broker.upstox_client import UpstoxBroker
from pprint import pprint

print("=" * 60)
print("TESTING INTRADAY API")
print("=" * 60)

broker = UpstoxBroker()

data = broker.get_intraday_1min("NSE_INDEX|Nifty 50")

print(type(data))
pprint(data)

print("=" * 60)