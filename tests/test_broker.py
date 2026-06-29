from broker.upstox_client import UpstoxBroker

broker = UpstoxBroker()

price = broker.get_ltp("NSE_INDEX|Nifty 50")

print("NIFTY Price:", price)