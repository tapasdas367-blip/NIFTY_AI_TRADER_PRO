import inspect
import upstox_client

print("=" * 60)
print("Function Signature")
print("=" * 60)

print(
    inspect.signature(
        upstox_client.HistoryV3Api.get_historical_candle_data
    )
)