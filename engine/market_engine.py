from collections import deque
from datetime import datetime

import numpy as np
import pandas as pd

from ta.trend import EMAIndicator, MACD
from ta.momentum import RSIIndicator
from ta.volatility import AverageTrueRange

from engine.logger import get_logger
from engine.candle_builder import CandleBuilder


class MarketEngine:
    """
    Production Market Engine

    Responsibilities
    ----------------
    1. Build 1-minute candles
    2. Store candle history
    3. Calculate indicators
    4. Supply indicator values to SignalEngine
    """

    MAX_HISTORY = 500

    EMA_FAST = 9
    EMA_SLOW = 20
    EMA_TREND = 50

    RSI_PERIOD = 14

    ATR_PERIOD = 14

    AVG_VOL_PERIOD = 20

    def __init__(self):

        self.logger = get_logger()

        self.builder = CandleBuilder()

        self.completed_candles = deque(
            maxlen=self.MAX_HISTORY
        )

        self.latest_indicators = None

        self.logger.info(
            "Market Engine Started"
        )

    # =====================================================
    # RECEIVE LIVE TICK
    # =====================================================

    def on_tick(self, feed):

        if not isinstance(feed, dict):
            return None

        try:

            price = float(
                feed.get("price", 0)
            )

            if price <= 0:
                return None

            timestamp = feed.get(
                "timestamp",
                datetime.now()
            )

            instrument = feed.get(
                "instrument",
                ""
            )

            self.builder.add_tick(
                price=price,
                timestamp=timestamp
            )

            current = self.builder.get_current_candle()

            finished = self.builder.get_completed_candle()

            if current:

                current["price"] = price
                current["instrument"] = instrument

            if finished:

                finished["price"] = price
                finished["instrument"] = instrument

                self.completed_candles.append(
                    finished
                )

                self.logger.info(
                    f"Completed Candle : {finished['time']}"
                )

                self._calculate_indicators()

            return current

        except Exception as e:

            self.logger.exception(e)

            return None
    # =====================================================
    # DATAFRAME
    # =====================================================

    def _get_dataframe(self):

        if len(self.completed_candles) < 20:
            return None

        df = pd.DataFrame(
            list(self.completed_candles)
        )

        for col in (
            "open",
            "high",
            "low",
            "close",
            "volume",
        ):
            df[col] = pd.to_numeric(
                df[col],
                errors="coerce"
            )

        df.dropna(inplace=True)

        if len(df) < 20:
            return None

        return df

    # =====================================================
    # HEIKIN ASHI
    # =====================================================

    def _calculate_heikin_ashi(self, df):

        ha = df.copy()

        ha["ha_close"] = (

            ha["open"] +

            ha["high"] +

            ha["low"] +

            ha["close"]

        ) / 4

        ha_open = []

        for i in range(len(ha)):

            if i == 0:

                ha_open.append(

                    (

                        ha.iloc[0]["open"]

                        +

                        ha.iloc[0]["close"]

                    ) / 2

                )

            else:

                ha_open.append(

                    (

                        ha_open[i - 1]

                        +

                        ha.iloc[i - 1]["ha_close"]

                    ) / 2

                )

        ha["ha_open"] = ha_open

        ha["ha_high"] = ha[
            ["high", "ha_open", "ha_close"]
        ].max(axis=1)

        ha["ha_low"] = ha[
            ["low", "ha_open", "ha_close"]
        ].min(axis=1)

        return ha
    # =====================================================
    # INDICATOR CALCULATION
    # =====================================================

    def _calculate_indicators(self):

        df = self._get_dataframe()

        if df is None:
            return

        try:

            # ---------------- EMA ----------------

            df["ema_fast"] = EMAIndicator(
                close=df["close"],
                window=self.EMA_FAST
            ).ema_indicator()

            df["ema_slow"] = EMAIndicator(
                close=df["close"],
                window=self.EMA_SLOW
            ).ema_indicator()

            df["ema_trend"] = EMAIndicator(
                close=df["close"],
                window=self.EMA_TREND
            ).ema_indicator()

            # ---------------- MACD ----------------

            macd = MACD(
                close=df["close"],
                window_fast=12,
                window_slow=26,
                window_sign=9
            )

            df["macd"] = macd.macd()

            df["macd_signal"] = macd.macd_signal()

            df["macd_hist"] = macd.macd_diff()

            # ---------------- RSI ----------------

            df["rsi"] = RSIIndicator(
                close=df["close"],
                window=self.RSI_PERIOD
            ).rsi()

            # ---------------- ATR ----------------

            atr = AverageTrueRange(
                high=df["high"],
                low=df["low"],
                close=df["close"],
                window=self.ATR_PERIOD
            )

            df["atr"] = atr.average_true_range()

            # ---------------- VWAP ----------------

            typical_price = (
                df["high"] +
                df["low"] +
                df["close"]
            ) / 3

            cumulative_tp_vol = (
                typical_price * df["volume"]
            ).cumsum()

            cumulative_vol = (
                df["volume"].cumsum()
            )

            df["vwap"] = (
                cumulative_tp_vol /
                cumulative_vol.replace(0, np.nan)
            )

            # ---------------- Average Volume ----------------

            df["avg_volume"] = (
                df["volume"]
                .rolling(self.AVG_VOL_PERIOD)
                .mean()
            )

            # ---------------- Heikin Ashi ----------------

            ha = self._calculate_heikin_ashi(df)

            latest = df.iloc[-1]

            latest_ha = ha.iloc[-1]
            self.latest_indicators = {

                "timestamp": latest["time"],

                "price": float(latest["close"]),

                "open": float(latest["open"]),

                "high": float(latest["high"]),

                "low": float(latest["low"]),

                "close": float(latest["close"]),

                "volume": float(latest["volume"]),

                "avg_volume": float(
                    latest["avg_volume"]
                ) if pd.notna(
                    latest["avg_volume"]
                ) else 0,

                "ema_fast": float(
                    latest["ema_fast"]
                ),

                "ema_slow": float(
                    latest["ema_slow"]
                ),

                "ema_trend": float(
                    latest["ema_trend"]
                ),

                "macd": float(
                    latest["macd"]
                ),

                "macd_signal": float(
                    latest["macd_signal"]
                ),

                "macd_hist": float(
                    latest["macd_hist"]
                ),

                "rsi": float(
                    latest["rsi"]
                ),

                "atr": float(
                    latest["atr"]
                ),

                "vwap": float(
                    latest["vwap"]
                ),

                "ha_open": float(
                    latest_ha["ha_open"]
                ),

                "ha_close": float(
                    latest_ha["ha_close"]
                ),

                "ha_high": float(
                    latest_ha["ha_high"]
                ),

                "ha_low": float(
                    latest_ha["ha_low"]
                ),

                "ha_green": bool(
                    latest_ha["ha_close"] >
                    latest_ha["ha_open"]
                ),

                "ha_red": bool(
                    latest_ha["ha_close"] <
                    latest_ha["ha_open"]
                ),

                "option_price": float(
                    latest["close"]
                )

            }

        except Exception as e:

            self.logger.exception(
                f"Indicator Calculation Error : {e}"
            )
    # =====================================================
    # LATEST INDICATORS
    # =====================================================

    def get_latest_indicators(self):

        return self.latest_indicators

    # =====================================================
    # CURRENT CANDLE
    # =====================================================

    def current_candle(self):

        return self.builder.get_current_candle()

    # =====================================================
    # LAST COMPLETED CANDLE
    # =====================================================

    def last_candle(self):

        if not self.completed_candles:
            return None

        return self.completed_candles[-1]

    # =====================================================
    # HISTORY
    # =====================================================

    def candle_history(self):

        return list(self.completed_candles)

    # =====================================================
    # COUNT
    # =====================================================

    def candle_count(self):

        return len(self.completed_candles)
    # =====================================================
    # RESET
    # =====================================================

    def reset(self):

        self.completed_candles.clear()

        self.latest_indicators = None

        self.builder = CandleBuilder()

        self.logger.info(
            "Market Engine Reset"
        )

    # =====================================================
    # STATUS
    # =====================================================

    def statistics(self):

        return {

            "completed_candles": len(
                self.completed_candles
            ),

            "current_candle": self.builder.get_current_candle(),

            "last_candle": self.last_candle(),

            "indicators_ready": (
                self.latest_indicators is not None
            )

        }

    # =====================================================
    # READY
    # =====================================================

    def is_ready(self):

        return self.latest_indicators is not None