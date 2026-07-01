class StrategyEngine:

    def __init__(self):

        self.position = None
        self.last_signal = "WAIT"

    def generate_signal(self, indicator):

        ema6 = indicator["EMA6"]
        ema20 = indicator["EMA20"]
        ema50 = indicator["EMA50"]

        close = indicator["CLOSE"]

        green = indicator["HA_GREEN"]

        trend = indicator["TREND"]

        signal = "WAIT"

        confidence = 0

        reason = []

        # ==========================
        # BUY
        # ==========================

        if (
            ema6 > ema20 > ema50
            and green
            and trend == "UP"
        ):

            confidence = 100

            signal = "BUY"

            reason = [
                "EMA Bullish",
                "Heiken Ashi Green",
                "Trend UP"
            ]

        # ==========================
        # SELL
        # ==========================

        elif (
            ema6 < ema20 < ema50
            and (not green)
            and trend == "DOWN"
        ):

            confidence = 100

            signal = "SELL"

            reason = [
                "EMA Bearish",
                "Heiken Ashi Red",
                "Trend DOWN"
            ]

        else:

            reason.append("No valid setup")

        # ==========================
        # Duplicate Prevention
        # ==========================

        if signal == self.last_signal:

            signal = "WAIT"

            reason.append("Duplicate Signal Blocked")

        if signal in ("BUY", "SELL"):

            self.last_signal = signal

        return {

            "signal": signal,

            "confidence": confidence,

            "reason": reason,

            "trend": trend,

            "price": close

        }