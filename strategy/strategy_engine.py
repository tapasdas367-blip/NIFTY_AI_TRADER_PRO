class StrategyEngine:

    def __init__(self):

        self.last_signal = "WAIT"

    # ===================================================
    # GENERATE SIGNAL
    # ===================================================

    def generate_signal(self, indicator):

        ema6 = indicator["EMA6"]
        ema20 = indicator["EMA20"]
        ema50 = indicator["EMA50"]

        trend = indicator["TREND"]

        green = indicator["HA_GREEN"]

        close = indicator["CLOSE"]

        signal = "WAIT"

        confidence = 0

        reasons = []

        score = 0

        # ==============================
        # EMA Alignment
        # ==============================

        if ema6 > ema20 > ema50:

            score += 40

            reasons.append("EMA Bullish")

        elif ema6 < ema20 < ema50:

            score -= 40

            reasons.append("EMA Bearish")

        # ==============================
        # Heiken Ashi
        # ==============================

        if green:

            score += 20

            reasons.append("HA Green")

        else:

            score -= 20

            reasons.append("HA Red")

        # ==============================
        # Trend
        # ==============================

        if trend == "UP":

            score += 40

            reasons.append("Trend UP")

        elif trend == "DOWN":

            score -= 40

            reasons.append("Trend DOWN")

        # ==============================
        # BUY
        # ==============================

        if score >= 80:

            signal = "BUY"

            confidence = score

        # ==============================
        # SELL
        # ==============================

        elif score <= -80:

            signal = "SELL"

            confidence = abs(score)

        else:

            signal = "WAIT"

            confidence = abs(score)

        # ==============================
        # Prevent Duplicate Trades
        # ==============================

        if signal == self.last_signal:

            signal = "WAIT"

            reasons.append("Duplicate Blocked")

        if signal in ("BUY", "SELL"):

            self.last_signal = signal

        return {

            "signal": signal,

            "confidence": confidence,

            "trend": trend,

            "price": close,

            "reason": reasons,

            "score": score

        }