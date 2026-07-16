import pandas as pd


class HeikenAshiIndicator:
    """
    Professional Heiken Ashi Indicator
    """

    # =====================================================
    # CALCULATE
    # =====================================================

    def calculate(self, df):

        if df is None or len(df) == 0:
            return None

        ha = self.dataframe(df)

        latest = ha.iloc[-1]

        bullish = latest["HA_Close"] > latest["HA_Open"]

        bearish = latest["HA_Close"] < latest["HA_Open"]

        no_lower_wick = latest["HA_Low"] == min(
            latest["HA_Open"],
            latest["HA_Close"]
        )

        no_upper_wick = latest["HA_High"] == max(
            latest["HA_Open"],
            latest["HA_Close"]
        )

        return {

            "ha_open": float(latest["HA_Open"]),

            "ha_close": float(latest["HA_Close"]),

            "ha_high": float(latest["HA_High"]),

            "ha_low": float(latest["HA_Low"]),

            "bullish": bullish,

            "bearish": bearish,

            "strong_bullish": bullish and no_lower_wick,

            "strong_bearish": bearish and no_upper_wick

        }

    # =====================================================
    # DATAFRAME
    # =====================================================

    def dataframe(self, df):

        ha = pd.DataFrame(index=df.index)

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

                    (ha_open[i - 1] + ha["HA_Close"].iloc[i - 1]) / 2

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