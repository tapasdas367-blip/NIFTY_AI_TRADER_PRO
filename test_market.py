from broker.upstox_client import UpstoxBroker

broker = UpstoxBroker()

print("=" * 50)
print("TESTING UPSTOX CONNECTION")
print("=" * 50)

ltp = broker.get_ltp("NSE_INDEX|Nifty 50")

print("Returned Value:", ltp)
print("Type:", type(ltp))

if ltp is not None:
    print("\n✅ SUCCESS")
    print("NIFTY LTP =", ltp)
else:
    print("\n❌ FAILED")

print("=" * 50)