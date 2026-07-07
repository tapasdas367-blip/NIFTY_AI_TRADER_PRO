import pandas as pd
import numpy as np
from config.trading_config import TradingConfig
from data.candle_cache import CandleCache


class IndicatorEngine:

    def __init__(self):
        self.candles = pd.DataFrame()

    # ===================================================
    # ADD CANDLE
    # ===================================================

    def add_candle(self, candle):

        row = {
            "time": candle["time"],
            "open": candle["open"],
            "high": candle["high"],
            "low": candle["low"],
            "close": candle["close"],
            "volume": candle.get("volume", 0)
        }

        if len(self.candles) == 0:

            self.candles = pd.DataFrame([row])

            CandleCache.save(self.candles)

            return

        if self.candles.iloc[-1]["time"] == row["time"]:

            self.candles.iloc[-1] = row

            CandleCache.save(self.candles)

            return

        self.candles = pd.concat(
            [
                self.candles,
                pd.DataFrame([row])
            ],
            ignore_index=True
        )

        # Keep only latest 500 candles

        if len(self.candles) > 500:

            self.candles = (
                self.candles
                .tail(500)
                .reset_index(drop=True)
            )

        CandleCache.save(self.candles)

    # ===================================================
    # INFORMATION
    # ===================================================

    def candle_count(self):
        return len(self.candles)

    def dataframe(self):
        return self.candles.copy()

    # ===================================================
    # EMA
    # ===================================================

    def _ema(self, series, period):

        return (
            series
            .ewm(
                span=period,
                adjust=False
            )
            .mean()
        )

    # ===================================================
    # RSI
    # ===================================================

    def _rsi(self, close, period=14):

        delta = close.diff()

        gain = delta.clip(lower=0)

        loss = -delta.clip(upper=0)

        avg_gain = gain.rolling(period).mean()

        avg_loss = loss.rolling(period).mean()

        rs = avg_gain / avg_loss.replace(0, np.nan)

        rsi = 100 - (100 / (1 + rs))

        return rsi.fillna(50)

    # ===================================================
    # ATR
    # ===================================================

    def _atr(self, df, period=14):

        prev_close = df["close"].shift(1)

        tr1 = df["high"] - df["low"]

        tr2 = (df["high"] - prev_close).abs()

        tr3 = (df["low"] - prev_close).abs()

        tr = pd.concat(
            [
                tr1,
                tr2,
                tr3
            ],
            axis=1
        ).max(axis=1)

        atr = tr.rolling(period).mean()

        return atr.bfill().fillna(0)

    # ===================================================
    # VWAP
    # ===================================================

    def _vwap(self, df):

        tp = (
            df["high"]
            + df["low"]
            + df["close"]
        ) / 3

        volume = df["volume"].fillna(0)

        if volume.sum() == 0:
            return df["close"]

        pv = tp * volume

        return (
            pv.cumsum()
            /
            volume.cumsum().replace(0, np.nan)
        ).fillna(df["close"])

    # ===================================================
    # ADX
    # ===================================================

    def _adx(self, df, period=14):

        high = df["high"]

        low = df["low"]

        plus_dm = high.diff()

        minus_dm = -low.diff()

        plus_dm = plus_dm.where(
            (plus_dm > minus_dm)
            &
            (plus_dm > 0),
            0.0
        )

        minus_dm = minus_dm.where(
            (minus_dm > plus_dm)
            &
            (minus_dm > 0),
            0.0
        )

        atr = self._atr(df, period)

        plus_di = (
            100
            *
            (
                plus_dm.rolling(period).sum()
                /
                atr.replace(0, np.nan)
            )
        )

        minus_di = (
            100
            *
            (
                minus_dm.rolling(period).sum()
                /
                atr.replace(0, np.nan)
            )
        )
        dx = (
            (
                plus_di - minus_di
            ).abs()
            /
            (
                plus_di + minus_di
            ).replace(0, np.nan)
        ) * 100

        adx = dx.rolling(period).mean()

        return adx.fillna(20)

    # ===================================================
    # HEIKEN ASHI
    # ===================================================

    def _heiken_ashi(self, df):

        ha = pd.DataFrame(index=df.index)

        ha["Close"] = (
            df["open"]
            + df["high"]
            + df["low"]
            + df["close"]
        ) / 4

        ha_open = []

        for i in range(len(df)):

            if i == 0:

                ha_open.append(
                    (
                        df["open"].iloc[0]
                        +
                        df["close"].iloc[0]
                    ) / 2
                )

            else:

                ha_open.append(
                    (
                        ha_open[i - 1]
                        +
                        ha["Close"].iloc[i - 1]
                    ) / 2
                )

        ha["Open"] = ha_open
        ha["Green"] = ha["Close"] > ha["Open"]

        return ha

    # ===================================================
    # MAIN CALCULATION
    # ===================================================

    def calculate(self):

        df = self.candles.copy()

        # Need enough candles for EMA200
        if len(df) < 20:
            return None

        # ---------------- EMA ----------------

        df["EMA6"] = self._ema(
            df["close"],
            TradingConfig.EMA_FAST
        )

        df["EMA20"] = self._ema(
            df["close"],
            TradingConfig.EMA_SHORT
        )

        df["EMA50"] = self._ema(
            df["close"],
            TradingConfig.EMA_MEDIUM
        )

        df["EMA200"] = self._ema(
            df["close"],
            TradingConfig.EMA_LONG
        )

        # ---------------- RSI ----------------

        df["RSI"] = self._rsi(
            df["close"],
            TradingConfig.RSI_PERIOD
        )

        # ---------------- ATR ----------------

        df["ATR"] = self._atr(
            df,
            TradingConfig.ATR_PERIOD
        )

        # ---------------- ADX ----------------

        df["ADX"] = self._adx(
            df,
            TradingConfig.ADX_PERIOD
        )

        # ---------------- VWAP ----------------

        df["VWAP"] = self._vwap(df)

        # ---------------- Volume EMA ----------------

        df["VOL_EMA20"] = self._ema(
            df["volume"],
            TradingConfig.VOLUME_EMA
        )

        # ---------------- Heiken Ashi ----------------

        ha = self._heiken_ashi(df)

        latest = df.iloc[-1]
        latest_ha = ha.iloc[-1]

        # ---------------- Trend ----------------

        trend = "SIDEWAYS"

        if (
            latest["EMA20"] >
            latest["EMA50"] >
            latest["EMA200"]
        ):
            trend = "UP"

        elif (
            latest["EMA20"] <
            latest["EMA50"] <
            latest["EMA200"]
        ):
            trend = "DOWN"
        # ===================================================
        # DIRECTIONAL AI SCORE
        # ===================================================

        buy_score = 0
        sell_score = 0

        # ---------------- EMA Alignment ----------------

        if latest["EMA6"] > latest["EMA20"]:
            buy_score += 15
        else:
            sell_score += 15

        if latest["EMA20"] > latest["EMA50"]:
            buy_score += 15
        else:
            sell_score += 15

        if latest["EMA50"] > latest["EMA200"]:
            buy_score += 15
        else:
            sell_score += 15

        # ---------------- RSI ----------------

        if latest["RSI"] >= TradingConfig.RSI_BUY:
            buy_score += 15

        elif latest["RSI"] <= TradingConfig.RSI_SELL:
            sell_score += 15

        # ---------------- ADX ----------------
        # FIXED:
        # Previously this block incorrectly checked RSI again.

        if latest["ADX"] >= TradingConfig.ADX_TREND:
            buy_score += 10
            sell_score += 10

        # ---------------- Heiken Ashi ----------------

        if latest_ha["Green"]:
            buy_score += 10
        else:
            sell_score += 10

        # ---------------- VWAP ----------------

        if latest["close"] > latest["VWAP"]:
            buy_score += 10
        else:
            sell_score += 10

        # ---------------- Volume ----------------

        if latest["volume"] > latest["VOL_EMA20"]:
            buy_score += 5
            sell_score += 5

        # ---------------- Clamp Scores ----------------

        buy_score = min(100, int(buy_score))
        sell_score = min(100, int(sell_score))

        ai_score = max(buy_score, sell_score)

        confidence = min(
            100,
            abs(buy_score - sell_score)
        )

        # ---------------- Final Signal ----------------

        signal = "WAIT"

        if (
            buy_score >= TradingConfig.BUY_SCORE
            and buy_score > sell_score
        ):
            signal = "BUY"

        elif (
            sell_score >= TradingConfig.SELL_SCORE
            and sell_score > buy_score
        ):
            signal = "SELL"

        # ===================================================
        # SAFE NUMERIC CONVERSION
        # ===================================================

        atr = (
            0.0
            if pd.isna(latest["ATR"])
            else float(latest["ATR"])
        )

        adx = (
            20.0
            if pd.isna(latest["ADX"])
            else float(latest["ADX"])
        )
        # ===================================================
        # RETURN VALUES
        # ===================================================

        return {

            "EMA6": round(float(latest["EMA6"]), 2),
            "EMA20": round(float(latest["EMA20"]), 2),
            "EMA50": round(float(latest["EMA50"]), 2),
            "EMA200": round(float(latest["EMA200"]), 2),

            "RSI": round(float(latest["RSI"]), 2),
            "ATR": round(atr, 2),
            "ADX": round(adx, 2),

            "VWAP": round(float(latest["VWAP"]), 2),
            "VOL_EMA20": round(float(latest["VOL_EMA20"]), 2),

            "HA_GREEN": bool(latest_ha["Green"]),

            "VOLUME_HIGH": bool(
                latest["volume"] > latest["VOL_EMA20"]
            ),

            "TREND": trend,

            "BUY_SCORE": buy_score,
            "SELL_SCORE": sell_score,

            "AI_SCORE": ai_score,
            "CONFIDENCE": confidence,

            "SIGNAL": signal,

            "CLOSE": round(float(latest["close"]), 2),

            "TOTAL_CANDLES": len(df)

        }