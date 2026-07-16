import os
from datetime import datetime, timedelta

import pandas as pd
import requests
from dotenv import load_dotenv


load_dotenv()


class HistoryManager:
    """
    Historical Data Manager

    Responsibilities
    ----------------
    1. Download historical candles
    2. Download intraday candles
    3. Save cache
    4. Load cache
    5. Validate candles
    """

    BASE_URL = "https://api.upstox.com/v3/historical-candle"

    CACHE_DIR = "replay/history_cache"

    def __init__(self):

        self.access_token = os.getenv(
            "UPSTOX_ACCESS_TOKEN"
        )

        self.headers = {

            "Accept": "application/json",

            "Authorization": (
                f"Bearer {self.access_token}"
            )

        }

        os.makedirs(
            self.CACHE_DIR,
            exist_ok=True
        )
    # =====================================================
    # CACHE FILE
    # =====================================================

    def cache_file(
        self,
        instrument,
        from_date,
        to_date
    ):

        safe = instrument.replace("|", "_")

        return os.path.join(

            self.CACHE_DIR,

            f"{safe}_{from_date}_{to_date}.csv"

        )

    # =====================================================
    # CACHE EXISTS
    # =====================================================

    def cache_exists(

        self,

        instrument,

        from_date,

        to_date

    ):

        return os.path.exists(

            self.cache_file(

                instrument,

                from_date,

                to_date

            )

        )

    # =====================================================
    # LOAD CACHE
    # =====================================================

    def load_cache(

        self,

        instrument,

        from_date,

        to_date

    ):

        file = self.cache_file(

            instrument,

            from_date,

            to_date

        )

        if not os.path.exists(file):

            return None

        df = pd.read_csv(file)

        return df

    # =====================================================
    # SAVE CACHE
    # =====================================================

    def save_cache(

        self,

        instrument,

        from_date,

        to_date,

        df

    ):

        file = self.cache_file(

            instrument,

            from_date,

            to_date

        )

        df.to_csv(

            file,

            index=False

        )

        print(

            f"Saved cache : {file}"

        )
    # =====================================================
    # DOWNLOAD HISTORY
    # =====================================================

    def download_history(

        self,

        instrument,

        from_date,

        to_date

    ):

        if self.cache_exists(

            instrument,

            from_date,

            to_date

        ):

            print("Loading from cache...")

            return self.load_cache(

                instrument,

                from_date,

                to_date

            )

        print(

            f"Downloading : {from_date} -> {to_date}"

        )

        url = (

            f"{self.BASE_URL}/"

            f"{instrument}/"

            f"minutes/1/"

            f"{to_date}/"

            f"{from_date}"

        )

        response = requests.get(

            url,

            headers=self.headers,

            timeout=60

        )

        if response.status_code != 200:

            raise Exception(

                response.text

            )

        data = response.json()

        candles = data["data"]["candles"]

        rows = []

        for c in reversed(candles):

            rows.append({

                "time": c[0],

                "open": float(c[1]),

                "high": float(c[2]),

                "low": float(c[3]),

                "close": float(c[4]),

                "volume": float(c[5])

            })

        df = pd.DataFrame(rows)

        self.save_cache(

            instrument,

            from_date,

            to_date,

            df

        )

        return df
    # =====================================================
    # VALIDATE DATA
    # =====================================================

    def validate(self, df):

        if df is None or df.empty:

            raise Exception(
                "No historical data found."
            )

        required = [

            "time",

            "open",

            "high",

            "low",

            "close",

            "volume"

        ]

        for col in required:

            if col not in df.columns:

                raise Exception(
                    f"Missing column : {col}"
                )

        df = df.drop_duplicates(
            subset=["time"]
        )

        df = df.sort_values(
            "time"
        )

        df = df.reset_index(
            drop=True
        )

        numeric = [

            "open",

            "high",

            "low",

            "close",

            "volume"

        ]

        for col in numeric:

            df[col] = pd.to_numeric(

                df[col],

                errors="coerce"

            )

        df = df.dropna()

        return df
    # =====================================================
    # LOAD HISTORY
    # =====================================================

    def load(

        self,

        instrument,

        from_date,

        to_date

    ):

        df = self.download_history(

            instrument,

            from_date,

            to_date

        )

        df = self.validate(df)

        print("-" * 60)

        print("History Loaded Successfully")

        print(f"Instrument : {instrument}")

        print(f"From       : {from_date}")

        print(f"To         : {to_date}")

        print(f"Candles    : {len(df)}")

        print("-" * 60)

        return df