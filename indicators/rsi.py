import pandas as pd


def rsi(close, period=14):
    """
    Calculate RSI.
    Returns latest RSI value.
    """

    if len(close) < period + 1:
        return None

    s = pd.Series(close)

    delta = s.diff()

    gain = delta.clip(lower=0)

    loss = -delta.clip(upper=0)

    avg_gain = gain.rolling(period).mean()

    avg_loss = loss.rolling(period).mean()

    rs = avg_gain / avg_loss

    rsi = 100 - (100 / (1 + rs))

    return float(rsi.iloc[-1])