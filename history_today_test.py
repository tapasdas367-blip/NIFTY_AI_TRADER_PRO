import os
from dotenv import load_dotenv
import upstox_client

load_dotenv()

configuration = upstox_client.Configuration()
configuration.access_token = os.getenv("UPSTOX_ACCESS_TOKEN")

api = upstox_client.HistoryV3Api(
    upstox_client.ApiClient(configuration)
)

tests = [
    ("minute", 1),
    ("minutes", 1),
    ("day", 1),
    ("days", 1)
]

for unit, interval in tests:

    print("\n", "=" * 60)
    print("Testing:", unit, interval)
    print("=" * 60)

    try:

        r = api.get_historical_candle_data(
            "NSE_INDEX|Nifty 50",
            unit,
            interval,
            "2026-07-01"
        )

        print("SUCCESS")
        print(r)

    except Exception as e:
        print(e)