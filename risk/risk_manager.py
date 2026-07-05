class RiskManager:

    def __init__(self):

        self.risk_reward = 2.0

        self.trailing_multiplier = 1.0

    def calculate(self, signal, indicators):

        if signal == "WAIT":
            return None

        price = indicators["CLOSE"]

        atr = indicators["ATR"]

        if atr <= 0:
            atr = 20

        if signal == "BUY":

            sl = price - (1.5 * atr)

            target = price + (self.risk_reward * (price - sl))

        else:

            sl = price + (1.5 * atr)

            target = price - (self.risk_reward * (sl - price))

        return {

            "ENTRY": round(price,2),

            "SL": round(sl,2),

            "TARGET": round(target,2),

            "ATR": round(atr,2),

            "RR": self.risk_reward

        }