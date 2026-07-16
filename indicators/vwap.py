import pandas as pd


class VWAPIndicator:
    """
    Professional VWAP Indicator
    """

    def __init__(self):
        pass

    # =====================================================
    # CALCULATE
    # =====================================================

    def calculate(self, high, low, close, volume):

        if len(close) == 0:
            return None

        if not isinstance(high, pd.Series):
            high = pd.Series(high)

        if not isinstance(low, pd.Series):
            low = pd.Series(low)

        if not isinstance(close, pd.Series):
            close = pd.Series(close)

        if not isinstance(volume, pd.Series):
            volume = pd.Series(volume)

        typical_price = (high + low + close) / 3

        tpv = typical_price * volume

        cumulative_tpv = tpv.cumsum()

        cumulative_volume = volume.cumsum()

        vwap = cumulative_tpv / cumulative_volume

        latest = len(vwap) - 1

        price = float(close.iloc[latest])

        value = float(vwap.iloc[latest])

        return {

            "vwap": value,

            "price_above": price > value,

            "price_below": price < value,

            "distance": price - value

        }

    # =====================================================
    # DATAFRAME
    # =====================================================

    def dataframe(self, high, low, close, volume):

        if not isinstance(high, pd.Series):
            high = pd.Series(high)

        if not isinstance(low, pd.Series):
            low = pd.Series(low)

        if not isinstance(close, pd.Series):
            close = pd.Series(close)

        if not isinstance(volume, pd.Series):
            volume = pd.Series(volume)

        typical_price = (high + low + close) / 3

        tpv = typical_price * volume

        vwap = tpv.cumsum() / volume.cumsum()

        return pd.DataFrame({

            "VWAP": vwap

        })