import os
import requests
import pandas as pd

from datetime import datetime, timedelta

from dotenv import load_dotenv

load_dotenv()


ACCESS_TOKEN = os.getenv("UPSTOX_ACCESS_TOKEN")

HEADERS = {
    "Accept": "application/json",
    "Authorization": f"Bearer {ACCESS_TOKEN}"
}


class HistoryLoader:

    def __init__(self):

        self.base = (
            "https://api.upstox.com/v3/historical-candle"
        )

        self.cache_dir = "history_cache"

        os.makedirs(
            self.cache_dir,
            exist_ok=True
        )

    # =====================================================
    # CACHE FILE
    # =====================================================

    def _cache_file(
        self,
        instrument,
        date
    ):

        instrument = (
            instrument
            .replace("|", "_")
            .replace("/", "_")
        )

        return os.path.join(

            self.cache_dir,

            f"{instrument}_{date}.csv"

        )

    # =====================================================
    # SAVE CACHE
    # =====================================================

    def _save_cache(
        self,
        df,
        file
    ):

        if len(df):

            df.to_csv(
                file,
                index=False
            )

    # =====================================================
    # LOAD CACHE
    # =====================================================

    def _load_cache(
        self,
        file
    ):

        if os.path.exists(file):

            return pd.read_csv(file)

        return None
    # =====================================================
    # DATE RANGE
    # =====================================================

    def _date_range(
        self,
        from_date,
        to_date
    ):

        start = datetime.strptime(
            from_date,
            "%Y-%m-%d"
        )

        end = datetime.strptime(
            to_date,
            "%Y-%m-%d"
        )

        dates = []

        while start <= end:

            dates.append(

                start.strftime(
                    "%Y-%m-%d"
                )

            )

            start += timedelta(days=1)

        return dates


    # =====================================================
    # DOWNLOAD ONE DAY
    # =====================================================

    def _download_day(
        self,
        instrument_key,
        date
    ):

        url = (
            f"{self.base}/"
            f"{instrument_key}"
            f"/minutes/1/"
            f"{date}"
        )

        print(f"\nDownloading {date}...")
        print(f"URL: {url}")

        try:

            response = requests.get(
                url,
                headers=HEADERS,
                timeout=30
            )

            print("Status:", response.status_code)

            data = response.json()

            print(data)

            if response.status_code != 200:

                return pd.DataFrame()

            return self._parse(data)

        except Exception as e:

            print("Download Error:", e)

            return pd.DataFrame()
    # =====================================================
    # LOAD SINGLE DAY
    # =====================================================

    def load_date(
        self,
        instrument_key,
        date
    ):

        cache_file = self._cache_file(
            instrument_key,
            date
        )

        df = self._load_cache(
            cache_file
        )

        if df is not None:

            print(f"Loaded {date} from cache.")

            return df

        df = self._download_day(
            instrument_key,
            date
        )

        if len(df):

            df = df[
                df["time"].str.startswith(date)
            ].reset_index(drop=True)

            self._save_cache(
                df,
                cache_file
            )

        return df
    # =====================================================
    # LOAD HISTORY
    # =====================================================

    def load_history(
        self,
        instrument_key,
        from_date,
        to_date
    ):

        all_data = []

        dates = self._date_range(
            from_date,
            to_date
        )

        print("\nLoading Historical Data...\n")

        for date in dates:

            df = self.load_date(
                instrument_key,
                date
            )

            if len(df):

                all_data.append(df)

        if len(all_data) == 0:

            return pd.DataFrame()

        history = pd.concat(
            all_data,
            ignore_index=True
        )

        history.drop_duplicates(
            subset=["time"],
            inplace=True
        )

        history.sort_values(
            "time",
            inplace=True
        )

        history.reset_index(
            drop=True,
            inplace=True
        )

        print(
            f"\nTotal Candles Loaded : {len(history)}"
        )

        return history
    # =====================================================
    # PARSE API RESPONSE
    # =====================================================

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

    # =====================================================
    # LOAD LAST 200 CANDLES
    # =====================================================

    def load_last_200(
        self,
        instrument_key="NSE_INDEX|Nifty 50"
    ):

        today = datetime.now()

        from_date = (
            today - timedelta(days=30)
        ).strftime("%Y-%m-%d")

        to_date = today.strftime("%Y-%m-%d")

        df = self.load_history(
            instrument_key,
            from_date,
            to_date
        )

        if len(df) == 0:
            return df

        return df.tail(200).reset_index(drop=True)