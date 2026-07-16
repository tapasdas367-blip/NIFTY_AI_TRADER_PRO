import pandas as pd

from indicators.ema import EMAIndicator
from indicators.macd import MACDIndicator
from indicators.rsi import RSIIndicator
from indicators.vwap import VWAPIndicator
from indicators.heiken_ashi import HeikenAshiIndicator
from indicators.supertrend import SuperTrendIndicator


class IndicatorEngineV2:
    """
    Production Indicator Engine
    """

    MAX_CANDLES = 500

    def __init__(self):

        self.candles = pd.DataFrame()

        self.ema6 = EMAIndicator(6)
        self.ema20 = EMAIndicator(20)
        self.ema50 = EMAIndicator(50)
        self.ema200 = EMAIndicator(200)

        self.macd = MACDIndicator()

        self.rsi = RSIIndicator()

        self.vwap = VWAPIndicator()

        self.heiken = HeikenAshiIndicator()

        self.supertrend = SuperTrendIndicator()
    # =====================================================
    # ADD CANDLE
    # =====================================================

    def add_candle(self, candle):

        row = {

            "time": candle["time"],
            "open": candle["open"],
            "high": candle["high"],
            "low": candle["low"],
            "close": candle["close"],
            "volume": candle.get("volume", 0)

        }

        if self.candles.empty:

            self.candles = pd.DataFrame([row])
            return

        if self.candles.iloc[-1]["time"] == row["time"]:

            self.candles.iloc[-1] = row
            return

        self.candles = pd.concat(
            [
                self.candles,
                pd.DataFrame([row])
            ],
            ignore_index=True
        )

        if len(self.candles) > self.MAX_CANDLES:

            self.candles = (
                self.candles
                .tail(self.MAX_CANDLES)
                .reset_index(drop=True)
            )

    # =====================================================
    # INFORMATION
    # =====================================================

    def candle_count(self):

        return len(self.candles)

    def dataframe(self):

        return self.candles.copy()

    def reset(self):

        self.candles = pd.DataFrame()
    # =====================================================
    # READY
    # =====================================================

    def is_ready(self):

        return len(self.candles) >= 200

    # =====================================================
    # CALCULATE INDICATORS
    # =====================================================

    def calculate(self):

        if not self.is_ready():
            return None

        df = self.candles.copy()

        close = df["close"]
        high = df["high"]
        low = df["low"]
        volume = df["volume"]

        result = {}

        result["ema6"] = self.ema6.calculate(close)
        result["ema20"] = self.ema20.calculate(close)
        result["ema50"] = self.ema50.calculate(close)
        result["ema200"] = self.ema200.calculate(close)

        result["macd"] = self.macd.calculate(close)

        result["rsi"] = self.rsi.calculate(close)

        result["vwap"] = self.vwap.calculate(
            high,
            low,
            close,
            volume
        )

        ohlc = df.rename(
            columns={
                "open": "Open",
                "high": "High",
                "low": "Low",
                "close": "Close"
            }
        )

        result["heiken_ashi"] = self.heiken.calculate(
            ohlc
        )

        result["supertrend"] = self.supertrend.calculate(
            high,
            low,
            close
        )

        return result
    # =====================================================
    # AI SCORE
    # =====================================================

    def ai_score(self):

        data = self.calculate()

        if data is None:
            return None

        buy = 0
        sell = 0

        # EMA
        if data["ema20"]["price_above"]:
            buy += 1
        else:
            sell += 1

        if data["ema50"]["price_above"]:
            buy += 1
        else:
            sell += 1

        # MACD
        if data["macd"]["bullish_cross"]:
            buy += 2

        if data["macd"]["bearish_cross"]:
            sell += 2

        # RSI
        if data["rsi"]["bullish"]:
            buy += 1

        if data["rsi"]["bearish"]:
            sell += 1

        # VWAP
        if data["vwap"]["price_above"]:
            buy += 1
        else:
            sell += 1

        # Heiken Ashi
        if data["heiken_ashi"]["strong_bullish"]:
            buy += 2

        if data["heiken_ashi"]["strong_bearish"]:
            sell += 2

        # SuperTrend
        if data["supertrend"]["bullish"]:
            buy += 2

        if data["supertrend"]["bearish"]:
            sell += 2

        if buy > sell:

            signal = "BUY"

        elif sell > buy:

            signal = "SELL"

        else:

            signal = "WAIT"

        confidence = round(

            max(buy, sell) /

            max(1, buy + sell)

            * 100,

            1

        )

        return {

            "buy_score": buy,

            "sell_score": sell,

            "confidence": confidence,

            "signal": signal,

            "indicators": data

        }
    # =====================================================
    # LATEST RESULT
    # =====================================================

    def latest(self):

        return self.ai_score()

    # =====================================================
    # MARKET TREND
    # =====================================================

    def trend(self):

        data = self.ai_score()

        if data is None:
            return "UNKNOWN"

        return data["signal"]

    # =====================================================
    # CONFIDENCE
    # =====================================================

    def confidence(self):

        data = self.ai_score()

        if data is None:
            return 0

        return data["confidence"]

    # =====================================================
    # SUMMARY
    # =====================================================

    def summary(self):

        data = self.ai_score()

        if data is None:

            return {

                "ready": False,

                "signal": "WAIT",

                "confidence": 0

            }

        return {

            "ready": True,

            "signal": data["signal"],

            "confidence": data["confidence"],

            "buy_score": data["buy_score"],

            "sell_score": data["sell_score"]

        }