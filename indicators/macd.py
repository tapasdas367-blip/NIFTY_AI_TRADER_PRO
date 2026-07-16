import pandas as pd


class MACDIndicator:
    """
    Professional MACD Indicator
    """

    def __init__(self, fast=12, slow=26, signal=9):

        self.fast = fast
        self.slow = slow
        self.signal = signal

    # =====================================================
    # CALCULATE
    # =====================================================

    def calculate(self, close):

        if len(close) < self.slow:
            return None

        fast_ema = close.ewm(
            span=self.fast,
            adjust=False
        ).mean()

        slow_ema = close.ewm(
            span=self.slow,
            adjust=False
        ).mean()

        macd = fast_ema - slow_ema

        signal = macd.ewm(
            span=self.signal,
            adjust=False
        ).mean()

        histogram = macd - signal

        latest = len(macd) - 1

        bullish = False
        bearish = False

        if latest >= 1:

            bullish = (
                macd.iloc[latest - 1] <= signal.iloc[latest - 1]
                and
                macd.iloc[latest] > signal.iloc[latest]
            )

            bearish = (
                macd.iloc[latest - 1] >= signal.iloc[latest - 1]
                and
                macd.iloc[latest] < signal.iloc[latest]
            )

        trend = "SIDEWAYS"

        if histogram.iloc[latest] > 0:
            trend = "BULLISH"

        elif histogram.iloc[latest] < 0:
            trend = "BEARISH"

        return {

            "macd": float(macd.iloc[latest]),

            "signal": float(signal.iloc[latest]),

            "histogram": float(histogram.iloc[latest]),

            "bullish_cross": bullish,

            "bearish_cross": bearish,

            "trend": trend

        }

    # =====================================================
    # DATAFRAME
    # =====================================================

    def dataframe(self, close):

        fast = close.ewm(
            span=self.fast,
            adjust=False
        ).mean()

        slow = close.ewm(
            span=self.slow,
            adjust=False
        ).mean()

        macd = fast - slow

        signal = macd.ewm(
            span=self.signal,
            adjust=False
        ).mean()

        histogram = macd - signal

        return pd.DataFrame({

            "MACD": macd,

            "SIGNAL": signal,

            "HISTOGRAM": histogram

        })