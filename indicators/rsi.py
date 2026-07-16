import pandas as pd


class RSIIndicator:
    """
    Professional RSI Indicator
    """

    def __init__(self, period=14):

        self.period = period

    # =====================================================
    # CALCULATE
    # =====================================================

    def calculate(self, close):

        if len(close) < self.period + 1:
            return None

        if not isinstance(close, pd.Series):
            close = pd.Series(close)

        delta = close.diff()

        gain = delta.clip(lower=0)

        loss = -delta.clip(upper=0)

        avg_gain = gain.rolling(
            self.period
        ).mean()

        avg_loss = loss.rolling(
            self.period
        ).mean()

        rs = avg_gain / avg_loss

        rsi = 100 - (100 / (1 + rs))

        latest = float(rsi.iloc[-1])

        if latest >= 70:
            state = "OVERBOUGHT"

        elif latest <= 30:
            state = "OVERSOLD"

        else:
            state = "NEUTRAL"

        return {

            "rsi": latest,

            "period": self.period,

            "state": state,

            "bullish": latest > 50,

            "bearish": latest < 50

        }

    # =====================================================
    # DATAFRAME
    # =====================================================

    def dataframe(self, close):

        if not isinstance(close, pd.Series):
            close = pd.Series(close)

        delta = close.diff()

        gain = delta.clip(lower=0)

        loss = -delta.clip(upper=0)

        avg_gain = gain.rolling(
            self.period
        ).mean()

        avg_loss = loss.rolling(
            self.period
        ).mean()

        rs = avg_gain / avg_loss

        rsi = 100 - (100 / (1 + rs))

        return pd.DataFrame({

            "RSI": rsi

        })