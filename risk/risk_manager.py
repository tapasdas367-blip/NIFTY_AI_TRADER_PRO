class RiskManager:

    def __init__(self):

        # NIFTY Defaults
        self.stoploss_points = 20

        self.risk_reward = 2

        self.trailing_sl = True

    # =====================================================
    # CALCULATE TRADE
    # =====================================================

    def calculate(self, signal, price):

        if signal == "BUY":

            entry = float(price)

            stoploss = entry - self.stoploss_points

            target = entry + (
                self.stoploss_points * self.risk_reward
            )

        elif signal == "SELL":

            entry = float(price)

            stoploss = entry + self.stoploss_points

            target = entry - (
                self.stoploss_points * self.risk_reward
            )

        else:

            return None

        risk = abs(entry - stoploss)

        reward = abs(target - entry)

        return {

            "Signal": signal,

            "Entry": round(entry, 2),

            "StopLoss": round(stoploss, 2),

            "Target": round(target, 2),

            "Risk": round(risk, 2),

            "Reward": round(reward, 2),

            "RiskReward": f"1:{self.risk_reward}",

            "TrailingSL": self.trailing_sl

        }