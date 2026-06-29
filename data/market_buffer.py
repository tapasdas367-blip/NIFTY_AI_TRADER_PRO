import pandas as pd


class MarketBuffer:

    def __init__(self, max_candles=500):
        self.df = pd.DataFrame(
            columns=[
                "time",
                "open",
                "high",
                "low",
                "close",
                "volume"
            ]
        )

        self.max_candles = max_candles

    def add_candle(self, candle):

        self.df.loc[len(self.df)] = [
            candle["time"],
            candle["open"],
            candle["high"],
            candle["low"],
            candle["close"],
            candle["volume"]
        ]

        if len(self.df) > self.max_candles:
            self.df = self.df.iloc[-self.max_candles:].reset_index(drop=True)

    def get_dataframe(self):
        return self.df.copy()