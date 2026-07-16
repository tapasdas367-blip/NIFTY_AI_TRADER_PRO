"""
broker/market_data.py
NIFTY AI TRADER PRO
Market Data Service
Compatible with Upstox SDK 2.28.0
"""

from __future__ import annotations

import time
from typing import Optional

import pandas as pd


class MarketData:

    def __init__(self, broker):

        self.broker = broker

    # ==========================================================
    # LIVE LTP
    # ==========================================================

    def get_ltp(self, instrument: str) -> Optional[float]:

        try:

            return self.broker.get_ltp(instrument)

        except Exception as e:

            print("MarketData LTP Error:", e)

            return None

    # ==========================================================
    # INTRADAY DATA
    # ==========================================================

    def get_intraday_dataframe(
        self,
        instrument: str,
        retry: int = 3
    ) -> pd.DataFrame:

        for _ in range(retry):

            try:

                data = self.broker.get_intraday_1min(instrument)

                if data is None:
                    time.sleep(1)
                    continue

                candles = data["data"]["candles"]

                df = pd.DataFrame(
                    candles,
                    columns=[
                        "datetime",
                        "open",
                        "high",
                        "low",
                        "close",
                        "volume",
                        "oi",
                    ],
                )

                df["datetime"] = pd.to_datetime(df["datetime"])

                df.sort_values(
                    "datetime",
                    inplace=True,
                )

                df.reset_index(
                    drop=True,
                    inplace=True,
                )

                return df

            except Exception as e:

                print("Intraday Error:", e)

                time.sleep(1)

        return pd.DataFrame()

    # ==========================================================
    # HISTORICAL DATA
    # ==========================================================

    def get_history_dataframe(
        self,
        instrument: str,
        date: str,
        retry: int = 3,
    ) -> pd.DataFrame:

        for _ in range(retry):

            try:

                data = self.broker.get_history(
                    instrument,
                    date,
                )

                if data is None:
                    time.sleep(1)
                    continue

                candles = data["data"]["candles"]

                df = pd.DataFrame(
                    candles,
                    columns=[
                        "datetime",
                        "open",
                        "high",
                        "low",
                        "close",
                        "volume",
                        "oi",
                    ],
                )

                df["datetime"] = pd.to_datetime(df["datetime"])

                df.sort_values(
                    "datetime",
                    inplace=True,
                )

                df.reset_index(
                    drop=True,
                    inplace=True,
                )

                return df

            except Exception as e:

                print("History Error:", e)

                time.sleep(1)

        return pd.DataFrame()

    # ==========================================================
    # MARKET STATUS
    # ==========================================================

    def is_market_available(self, instrument: str) -> bool:

        ltp = self.get_ltp(instrument)

        return ltp is not None