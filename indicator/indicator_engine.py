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

    def candle_count(self):

        return len(self.candles)

    def get_dataframe(self):

        return self.candles.copy()

    def calculate(self):

        df = self.candles.copy()

        if len(df) < 50:
            return None

        # ============================
        # EMA
        # ============================

        df["EMA6"] = df["close"].ewm(
            span=6,
            adjust=False
        ).mean()

        df["EMA20"] = df["close"].ewm(
            span=20,
            adjust=False
        ).mean()

        df["EMA50"] = df["close"].ewm(
            span=50,
            adjust=False
        ).mean()

        # ============================
        # Heiken Ashi
        # ============================

        ha = pd.DataFrame(index=df.index)

        ha["Close"] = (
            df["open"] +
            df["high"] +
            df["low"] +
            df["close"]
        ) / 4

        ha_open = []

        for i in range(len(df)):

            if i == 0:

                ha_open.append(
                    (df["open"].iloc[0] +
                     df["close"].iloc[0]) / 2
                )

            else:

                ha_open.append(
                    (
                        ha_open[i - 1] +
                        ha["Close"].iloc[i - 1]
                    ) / 2
                )

        ha["Open"] = ha_open

        ha["High"] = pd.concat(
            [
                df["high"],
                ha["Open"],
                ha["Close"]
            ],
            axis=1
        ).max(axis=1)

        ha["Low"] = pd.concat(
            [
                df["low"],
                ha["Open"],
                ha["Close"]
            ],
            axis=1
        ).min(axis=1)

        ha["Green"] = ha["Close"] > ha["Open"]

        # ============================
        # Trend
        # ============================

        latest = df.iloc[-1]
        latest_ha = ha.iloc[-1]

        if latest["EMA6"] > latest["EMA20"]:

            trend = "UP"

        elif latest["EMA6"] < latest["EMA20"]:

            trend = "DOWN"

        else:

            trend = "SIDEWAYS"

        # ============================
        # Signal
        # ============================

        signal = "NONE"

        if (
            latest["EMA6"] > latest["EMA20"]
            and latest["EMA20"] > latest["EMA50"]
            and latest_ha["Green"]
        ):

            signal = "BUY"

        elif (
            latest["EMA6"] < latest["EMA20"]
            and latest["EMA20"] < latest["EMA50"]
            and not latest_ha["Green"]
        ):

            signal = "SELL"

        # ============================
        # Return
        # ============================

        return {

            "EMA6": round(float(latest["EMA6"]), 2),

            "EMA20": round(float(latest["EMA20"]), 2),

            "EMA50": round(float(latest["EMA50"]), 2),

            "HA_GREEN": bool(latest_ha["Green"]),

            "TREND": trend,

            "SIGNAL": signal,

            "CLOSE": round(float(latest["close"]), 2),

            "TOTAL_CANDLES": len(df)

        }