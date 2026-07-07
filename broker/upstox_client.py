import os
from dotenv import load_dotenv
import upstox_client

load_dotenv()


class UpstoxBroker:

    def __init__(self):

        configuration = upstox_client.Configuration()
        configuration.access_token = os.getenv("UPSTOX_ACCESS_TOKEN")

        api_client = upstox_client.ApiClient(configuration)

        self.market = upstox_client.MarketQuoteApi(api_client)
        self.history = upstox_client.HistoryApi(api_client)

    # ==========================================
    # LIVE LTP
    # ==========================================
    def get_ltp(self, instrument):

        try:

            response = self.market.ltp(
                instrument,
                "2.0"
            )

            data = response.to_dict()

            response_key = instrument.replace("|", ":")

            return data["data"][response_key]["last_price"]

        except Exception as e:

            print("LTP Error:", e)
            return None

    # ==========================================
    # INTRADAY 1 MIN CANDLES
    # ==========================================
    def get_intraday_1min(self, instrument):

        try:

            response = self.history.get_intra_day_candle_data(
                instrument,
                "1minute",
                "2.0"
            )

            data = response.to_dict()

            print("\n" + "=" * 60)
            print("HISTORICAL API RESPONSE")
            print("=" * 60)
            print(data)
            print("=" * 60 + "\n")

            return data

        except Exception as e:

            print("History Error:", e)
            return None

    # ==========================================
    # HISTORICAL CANDLES
    # ==========================================
    def get_history(self, instrument, date):

        try:

            response = self.history.get_historical_candle_data(
                instrument,
                "1minute",
                date,
                "2.0"
            )

            return response.to_dict()

        except Exception as e:

            print("History Error:", e)
            return None