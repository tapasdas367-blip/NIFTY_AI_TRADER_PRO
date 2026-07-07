import os
import pandas as pd


class CandleCache:

    FILE = "data/candles.csv"

    @classmethod
    def save(cls, candles):

        try:

            if candles is None:
                return

            if len(candles) == 0:
                return

            os.makedirs("data", exist_ok=True)

            candles.to_csv(
                cls.FILE,
                index=False
            )

        except Exception as e:

            print("Cache Save Error:", e)

    @classmethod
    def load(cls):

        try:

            if not os.path.exists(cls.FILE):
                return None

            df = pd.read_csv(cls.FILE)

            if len(df) == 0:
                return None

            return df

        except Exception as e:

            print("Cache Load Error:", e)

            return None