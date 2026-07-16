from strategy.strategy_engine_v2 import StrategyEngineV2
from indicator.indicator_engine_v2 import IndicatorEngineV2
from dataclasses import dataclass


@dataclass
class SignalResult:

    signal: str

    confidence: int

    entry: float

    stoploss: float

    target: float

    reasons: list


class SignalEngine:

    """
    FINAL Signal Engine

    Strategy

    ✓ EMA Trend
    ✓ Heikin Ashi
    ✓ MACD
    ✓ VWAP
    ✓ Volume
    ✓ ATR Stoploss
    ✓ ATR Target

    Output

    BUY CE
    BUY PE
    WAIT
    """

    def __init__(self):

        # Confidence required
        self.minimum_score = 80

        # ATR Multipliers
        self.sl_multiplier = 0.50

        self.target_multiplier = 1.00

    # =====================================================
    # SAFE VALUE
    # =====================================================

    def value(self, data, key, default=0):

        try:
            return data.get(key, default)
        except Exception:
            return default
    # =====================================================
    # GENERATE SIGNAL
    # =====================================================

    def generate(self, data):

        reasons = []

        score = 0

        # -----------------------------
        # Read Values Safely
        # -----------------------------

        ema_fast = self.value(data, "ema_fast")
        ema_slow = self.value(data, "ema_slow")

        macd = self.value(data, "macd")
        macd_signal = self.value(data, "macd_signal")

        price = self.value(data, "price")

        vwap = self.value(data, "vwap")

        volume = self.value(data, "volume")
        avg_volume = self.value(data, "avg_volume")

        atr = self.value(data, "atr")

        option_price = self.value(data, "option_price")

        ha_green = self.value(data, "ha_green", False)
        ha_red = self.value(data, "ha_red", False)

        # =====================================================
        # BUY CE
        # =====================================================

        buy_score = 0
        buy_reason = []

        if ema_fast > ema_slow:
            buy_score += 20
            buy_reason.append("EMA Bullish")

        if ha_green:
            buy_score += 20
            buy_reason.append("Heikin Ashi Green")

        if macd > macd_signal:
            buy_score += 20
            buy_reason.append("MACD Bullish")

        if price > vwap:
            buy_score += 20
            buy_reason.append("Above VWAP")

        if volume > avg_volume:
            buy_score += 20
            buy_reason.append("High Volume")

        # =====================================================
        # BUY PE
        # =====================================================

        sell_score = 0
        sell_reason = []

        if ema_fast < ema_slow:
            sell_score += 20
            sell_reason.append("EMA Bearish")

        if ha_red:
            sell_score += 20
            sell_reason.append("Heikin Ashi Red")

        if macd < macd_signal:
            sell_score += 20
            sell_reason.append("MACD Bearish")

        if price < vwap:
            sell_score += 20
            sell_reason.append("Below VWAP")

        if volume > avg_volume:
            sell_score += 20
            sell_reason.append("High Volume")

        # =====================================================
        # BUY CE Decision
        # =====================================================

        if buy_score >= self.minimum_score:

            entry = float(option_price)

            sl = round(
                entry - (atr * self.sl_multiplier),
                2
            )

            target = round(
                entry + (atr * self.target_multiplier),
                2
            )

            return SignalResult(

                signal="BUY CE",

                confidence=buy_score,

                entry=entry,

                stoploss=sl,

                target=target,

                reasons=buy_reason

            )

        # =====================================================
        # BUY PE Decision
        # =====================================================

        if sell_score >= self.minimum_score:

            entry = float(option_price)

            sl = round(
                entry - (atr * self.sl_multiplier),
                2
            )

            target = round(
                entry + (atr * self.target_multiplier),
                2
            )

            return SignalResult(

                signal="BUY PE",

                confidence=sell_score,

                entry=entry,

                stoploss=sl,

                target=target,

                reasons=sell_reason

            )
        # =====================================================
        # WAIT
        # =====================================================

        confidence = max(
            buy_score,
            sell_score
        )

        reasons = (
            buy_reason
            if buy_score >= sell_score
            else sell_reason
        )

        # -----------------------------------------------------
        # Validation
        # -----------------------------------------------------

        if option_price <= 0:
            reasons.append("Invalid Option Price")

        if atr <= 0:
            reasons.append("ATR Not Ready")

        if volume <= 0:
            reasons.append("No Volume")

        if confidence < self.minimum_score:
            reasons.append("Confidence Below Threshold")

        return SignalResult(

            signal="WAIT",

            confidence=confidence,

            entry=0.0,

            stoploss=0.0,

            target=0.0,

            reasons=reasons

        )

    # =====================================================
    # STATUS
    # =====================================================

    def strategy_info(self):

        return {

            "name": "NIFTY AI TRADER PRO",

            "timeframe": "15 Minute",

            "trend_filter": "EMA",

            "minimum_score": self.minimum_score,

            "atr_sl_multiplier": self.sl_multiplier,

            "atr_target_multiplier": self.target_multiplier,

            "conditions": [

                "EMA",

                "Heikin Ashi",

                "MACD",

                "VWAP",

                "Volume"

            ]

        }