from broker.upstox_client import UpstoxBroker
import time

broker = UpstoxBroker()

while True:
    print(broker.get_ltp("NSE_INDEX|Nifty 50"))
    time.sleep(1)