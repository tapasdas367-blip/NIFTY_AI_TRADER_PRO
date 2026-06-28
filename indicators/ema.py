import pandas as pd


def ema(close, period=6):
    """
    Calculate Exponential Moving Average.
    Returns the latest EMA value.
    """

    if len(close) < period:
        return None

    s = pd.Series(close)

    return float(
        s.ewm(span=period, adjust=False).mean().iloc[-1]
    )