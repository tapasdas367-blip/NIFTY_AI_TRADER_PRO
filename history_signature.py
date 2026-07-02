import inspect
import upstox_client

api = upstox_client.HistoryV3Api

print("=" * 70)
print("FULL SIGNATURE")
print("=" * 70)

print(inspect.signature(api.get_historical_candle_data))

print("\n")

print("=" * 70)
print("DOCSTRING")
print("=" * 70)

print(api.get_historical_candle_data.__doc__)