import pandas as pd


class EMAIndicator:
    """
    Professional EMA Indicator
    """

    def __init__(self, period=6):

        self.period = period

    # =====================================================
    # CALCULATE
    # =====================================================

    def calculate(self, close):

        if len(close) < self.period:
            return None

        if not isinstance(close, pd.Series):
            close = pd.Series(close)

        ema = close.ewm(
            span=self.period,
            adjust=False
        ).mean()

        latest = len(ema) - 1

        return {

            "ema": float(ema.iloc[latest]),

            "price_above": float(close.iloc[latest]) > float(ema.iloc[latest]),

            "price_below": float(close.iloc[latest]) < float(ema.iloc[latest])

        }

    # =====================================================
    # DATAFRAME
    # =====================================================

    def dataframe(self, close):

        if not isinstance(close, pd.Series):
            close = pd.Series(close)

        return close.ewm(
            span=self.period,
            adjust=False
        ).mean()