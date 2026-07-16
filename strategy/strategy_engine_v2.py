from config.trading_config import TradingConfig


class StrategyEngineV2:
    """
    Professional Strategy Engine
    """

    def __init__(self, indicator_engine):

        self.indicator_engine = indicator_engine

        self.last_signal = "WAIT"

        self.last_trade_time = None

        self.last_reason = ""

    # =====================================================
    # READY
    # =====================================================

    def is_ready(self):

        return self.indicator_engine.is_ready()
    # =====================================================
    # GET INDICATORS
    # =====================================================

    def get_indicators(self):

        if not self.is_ready():
            return None

        return self.indicator_engine.latest()

    # =====================================================
    # MARKET STATUS
    # =====================================================

    def market_status(self):

        data = self.get_indicators()

        if data is None:

            return {

                "ready": False,

                "signal": "WAIT"

            }

        return {

            "ready": True,

            "signal": data["signal"],

            "confidence": data["confidence"],

            "buy_score": data["buy_score"],

            "sell_score": data["sell_score"]

        }
    # =====================================================
    # GENERATE SIGNAL
    # =====================================================

    def generate_signal(self):

        data = self.get_indicators()

        if data is None:

            return {

                "signal": "WAIT",

                "reason": "Indicators not ready"

            }

        if data["confidence"] < TradingConfig.MIN_CONFIDENCE:

            return {

                "signal": "WAIT",

                "reason": "Low Confidence"

            }

        signal = data["signal"]

        if signal == "BUY":

            return {

                "signal": "BUY_CE",

                "confidence": data["confidence"],

                "reason": "Bullish Strategy"

            }

        elif signal == "SELL":

            return {

                "signal": "BUY_PE",

                "confidence": data["confidence"],

                "reason": "Bearish Strategy"

            }

        return {

            "signal": "WAIT",

            "confidence": data["confidence"],

            "reason": "No Trade Setup"

        }
    # =====================================================
    # BUILD TRADE
    # =====================================================

    def build_trade(self, current_price):

        signal = self.generate_signal()

        if signal["signal"] == "WAIT":
            return signal

        entry = float(current_price)

        sl = entry - TradingConfig.DEFAULT_SL_POINTS

        target = entry + TradingConfig.DEFAULT_TARGET_POINTS

        if signal["signal"] == "BUY_PE":

            sl = entry + TradingConfig.DEFAULT_SL_POINTS

            target = entry - TradingConfig.DEFAULT_TARGET_POINTS

        risk = abs(entry - sl)

        reward = abs(target - entry)

        rr = round(reward / max(risk, 1), 2)

        return {

            "signal": signal["signal"],

            "entry": entry,

            "stop_loss": sl,

            "target": target,

            "risk_reward": rr,

            "confidence": signal["confidence"],

            "reason": signal["reason"]

        }
    # =====================================================
    # EXECUTE
    # =====================================================

    def execute(self, current_price):

        trade = self.build_trade(current_price)

        self.last_signal = trade["signal"]

        return trade

    # =====================================================
    # LAST SIGNAL
    # =====================================================

    def get_last_signal(self):

        return self.last_signal

    # =====================================================
    # RESET
    # =====================================================

    def reset(self):

        self.last_signal = "WAIT"

        self.last_trade_time = None

        self.last_reason = ""