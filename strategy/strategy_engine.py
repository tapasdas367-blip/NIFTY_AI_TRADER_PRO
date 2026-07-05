class StrategyEngine:

    def __init__(self):
        self.last_signal = "WAIT"

    def generate(self, ind):

        if ind is None:
            return "WAIT"

        score = ind["AI_SCORE"]

        trend = ind["TREND"]

        signal = ind["SIGNAL"]

        rsi = ind["RSI"]

        adx = ind["ADX"]

        close = ind["CLOSE"]

        ema20 = ind["EMA20"]

        ema50 = ind["EMA50"]

        ema200 = ind["EMA200"]

        # -----------------------------------------
        # Reject sideways market
        # -----------------------------------------

        if trend == "SIDEWAYS":
            return "WAIT"

        if adx < 22:
            return "WAIT"

        # -----------------------------------------
        # BUY FILTER
        # -----------------------------------------

        if signal == "BUY":

            if (
                score >= 80
                and close > ema20
                and ema20 > ema50
                and ema50 > ema200
                and rsi > 55
            ):

                self.last_signal = "BUY"

                return "BUY"

        # -----------------------------------------
        # SELL FILTER
        # -----------------------------------------

        if signal == "SELL":

            if (
                score >= 80
                and close < ema20
                and ema20 < ema50
                and ema50 < ema200
                and rsi < 45
            ):

                self.last_signal = "SELL"

                return "SELL"

        return "WAIT"