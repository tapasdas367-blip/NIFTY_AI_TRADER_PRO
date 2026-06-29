import pandas as pd


class IndicatorEngine:

    def __init__(self):

        self.candles = pd.DataFrame()

    def add_candle(self, candle):

        row = {
            "time": candle["time"],
            "open": candle["open"],
            "high": candle["high"],
            "low": candle["low"],
            "close": candle["close"],
            "volume": candle["volume"]
        }

        self.candles = pd.concat(
            [self.candles, pd.DataFrame([row])],
            ignore_index=True
        )

    def calculate(self):

        df = self.candles.copy()

        if len(df) < 30:
            return None

        # EMA 9
        df["EMA9"] = df["close"].ewm(span=9).mean()

        # EMA 20
        df["EMA20"] = df["close"].ewm(span=20).mean()

        # EMA 50
        df["EMA50"] = df["close"].ewm(span=50).mean()

        # Heiken Ashi

        ha = pd.DataFrame()

        ha["Close"] = (
            df["open"] +
            df["high"] +
            df["low"] +
            df["close"]
        ) / 4

        ha_open = []

        for i in range(len(df)):

            if i == 0:
                ha_open.append(df["open"].iloc[0])

            else:

                ha_open.append(
                    (
                        ha_open[i-1] +
                        ha["Close"].iloc[i-1]
                    ) / 2
                )

        ha["Open"] = ha_open

        ha["Green"] = ha["Close"] > ha["Open"]

        latest = df.iloc[-1]

        return {

            "EMA9": latest["EMA9"],

            "EMA20": latest["EMA20"],

            "EMA50": latest["EMA50"],

            "HA_GREEN": ha.iloc[-1]["Green"],

            "Close": latest["close"]

        }