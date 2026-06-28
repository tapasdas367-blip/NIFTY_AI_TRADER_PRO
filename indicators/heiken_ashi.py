import pandas as pd


def heiken_ashi(df):
    """
    Convert OHLC candles into Heiken Ashi candles.
    """

    ha = pd.DataFrame()

    ha["HA_Close"] = (
        df["Open"] +
        df["High"] +
        df["Low"] +
        df["Close"]
    ) / 4

    ha_open = []

    for i in range(len(df)):

        if i == 0:
            ha_open.append(
                (df["Open"].iloc[0] + df["Close"].iloc[0]) / 2
            )
        else:
            ha_open.append(
                (ha_open[i-1] + ha["HA_Close"].iloc[i-1]) / 2
            )

    ha["HA_Open"] = ha_open

    ha["HA_High"] = pd.concat(
        [
            df["High"],
            ha["HA_Open"],
            ha["HA_Close"]
        ],
        axis=1
    ).max(axis=1)

    ha["HA_Low"] = pd.concat(
        [
            df["Low"],
            ha["HA_Open"],
            ha["HA_Close"]
        ],
        axis=1
    ).min(axis=1)

    return ha