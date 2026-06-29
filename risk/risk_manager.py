class RiskManager:

    def __init__(self):

        self.risk_reward = 2

        self.stoploss_points = 20

    def calculate(self, signal, price):

        if signal == "BUY":

            entry = price

            stoploss = entry - self.stoploss_points

            target = entry + (
                self.stoploss_points * self.risk_reward
            )

        elif signal == "SELL":

            entry = price

            stoploss = entry + self.stoploss_points

            target = entry - (
                self.stoploss_points * self.risk_reward
            )

        else:

            return None

        return {

            "Signal": signal,

            "Entry": round(entry,2),

            "StopLoss": round(stoploss,2),

            "Target": round(target,2),

            "RiskReward": f"1:{self.risk_reward}"

        }