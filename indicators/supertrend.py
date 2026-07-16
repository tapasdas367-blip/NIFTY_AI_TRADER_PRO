import pandas as pd


class SuperTrendIndicator:
    """
    Professional SuperTrend Indicator
    """

    def __init__(self, period=10, multiplier=3):

        self.period = period
        self.multiplier = multiplier

    # =====================================================
    # CALCULATE
    # =====================================================

    def calculate(self, high, low, close):

        if len(close) < self.period + 1:
            return None

        df = self.dataframe(high, low, close)

        latest = df.iloc[-1]

        trend = "BULLISH" if latest["Trend"] == 1 else "BEARISH"

        return {

            "supertrend": float(latest["SuperTrend"]),

            "trend": trend,

            "bullish": latest["Trend"] == 1,

            "bearish": latest["Trend"] == -1,

            "price_above": float(close[-1]) > float(latest["SuperTrend"]),

            "price_below": float(close[-1]) < float(latest["SuperTrend"])

        }

    # =====================================================
    # DATAFRAME
    # =====================================================

    def dataframe(self, high, low, close):

        if not isinstance(high, pd.Series):
            high = pd.Series(high)

        if not isinstance(low, pd.Series):
            low = pd.Series(low)

        if not isinstance(close, pd.Series):
            close = pd.Series(close)

        df = pd.DataFrame()

        df["High"] = high
        df["Low"] = low
        df["Close"] = close

        hl2 = (df["High"] + df["Low"]) / 2

        tr = pd.concat([

            df["High"] - df["Low"],

            (df["High"] - df["Close"].shift()).abs(),

            (df["Low"] - df["Close"].shift()).abs()

        ], axis=1).max(axis=1)

        atr = tr.rolling(self.period).mean()

        upper = hl2 + self.multiplier * atr
        lower = hl2 - self.multiplier * atr

        trend = [1]

        supertrend = [lower.iloc[0] if pd.notna(lower.iloc[0]) else 0]

        for i in range(1, len(df)):

            if close.iloc[i] > upper.iloc[i - 1]:

                trend.append(1)

            elif close.iloc[i] < lower.iloc[i - 1]:

                trend.append(-1)

            else:

                trend.append(trend[-1])

            if trend[-1] == 1:

                supertrend.append(lower.iloc[i])

            else:

                supertrend.append(upper.iloc[i])

        df["ATR"] = atr
        df["UpperBand"] = upper
        df["LowerBand"] = lower
        df["Trend"] = trend
        df["SuperTrend"] = supertrend

        return df