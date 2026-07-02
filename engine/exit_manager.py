class ExitManager:

    def __init__(self):

        pass

    # ===================================================
    # CHECK EXIT
    # ===================================================

    def check(self, position, live_price):

        if position is None:
            return None

        side = position["side"]

        target = position["target"]

        stoploss = position["trailing_sl"]

        # ==============================
        # BUY Position
        # ==============================

        if side == "BUY":

            if live_price >= target:

                return {
                    "exit": True,
                    "reason": "TARGET",
                    "price": live_price
                }

            if live_price <= stoploss:

                return {
                    "exit": True,
                    "reason": "STOPLOSS",
                    "price": live_price
                }

        # ==============================
        # SELL Position
        # ==============================

        if side == "SELL":

            if live_price <= target:

                return {
                    "exit": True,
                    "reason": "TARGET",
                    "price": live_price
                }

            if live_price >= stoploss:

                return {
                    "exit": True,
                    "reason": "STOPLOSS",
                    "price": live_price
                }

        return None