import os
import requests
import pandas as pd
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

ACCESS_TOKEN = os.getenv("UPSTOX_ACCESS_TOKEN")

HEADERS = {
    "Accept": "application/json",
    "Authorization": f"Bearer {ACCESS_TOKEN}"
}


class HistoryLoader:

    def __init__(self):

        self.base = "https://api.upstox.com/v3/historical-candle"

    # -------------------------------------------------------

    def load_today_1min(self, instrument_key):

        print("\nDownloading today's candles...")

        # Try Intraday first
        url = f"{self.base}/intraday/{instrument_key}/minutes/1"

        try:

            r = requests.get(
                url,
                headers=HEADERS,
                timeout=30
            )

            if r.status_code == 200:

                df = self._parse(r.json())

                if len(df) > 0:

                    print(f"Downloaded {len(df)} candles.")

                    return df

        except Exception as e:

            print(e)

        print("Intraday returned no data.")

        print("Trying Historical API...")

        return self.load_previous_day(instrument_key)

    # -------------------------------------------------------

    def load_previous_day(self, instrument_key):

        today = datetime.now().strftime("%Y-%m-%d")

        url = (
            f"{self.base}/"
            f"{instrument_key}"
            f"/minutes/1/"
            f"{today}"
        )

        try:

            r = requests.get(
                url,
                headers=HEADERS,
                timeout=30
            )

            if r.status_code != 200:

                print(r.text)

                return pd.DataFrame()

            df = self._parse(r.json())

            print(f"Downloaded {len(df)} candles.")

            return df

        except Exception as e:

            print(e)

            return pd.DataFrame()

    # -------------------------------------------------------

    def _parse(self, data):

        candles = []

        try:

            raw = data["data"]["candles"]

            for c in reversed(raw):

                candles.append({

                    "time": c[0],

                    "open": float(c[1]),

                    "high": float(c[2]),

                    "low": float(c[3]),

                    "close": float(c[4]),

                    "volume": float(c[5])

                })

        except Exception as e:

            print("History Parse Error:", e)

            return pd.DataFrame()

        return pd.DataFrame(candles)