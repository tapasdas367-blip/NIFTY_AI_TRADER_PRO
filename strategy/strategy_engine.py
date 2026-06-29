class StrategyEngine:

    def __init__(self):
        pass

    def generate_signal(self, indicator):

        ema9 = indicator["EMA9"]
        ema20 = indicator["EMA20"]
        ema50 = indicator["EMA50"]

        close = indicator["Close"]
        green = indicator["HA_GREEN"]

        signal = "WAIT"
        confidence = 0
        reason = []

        # --------------------------
        # BUY CONDITIONS
        # --------------------------

        if ema9 > ema20 > ema50:

            reason.append("EMA Trend Up")
            confidence += 35

            if green:
                reason.append("Heiken Ashi Green")
                confidence += 30

            if close > ema9:
                reason.append("Price Above EMA9")
                confidence += 35

            if confidence >= 90:
                signal = "BUY"

        # --------------------------
        # SELL CONDITIONS
        # --------------------------

        elif ema9 < ema20 < ema50:

            reason.append("EMA Trend Down")
            confidence += 35

            if not green:
                reason.append("Heiken Ashi Red")
                confidence += 30

            if close < ema9:
                reason.append("Price Below EMA9")
                confidence += 35

            if confidence >= 90:
                signal = "SELL"

        else:

            reason.append("Sideways Market")

        return {

            "signal": signal,

            "confidence": confidence,

            "reason": reason

        }