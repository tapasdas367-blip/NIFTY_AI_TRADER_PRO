class PositionManager:

    def __init__(self):

        self.position = None

    # =====================================================
    # POSITION STATUS
    # =====================================================

    def has_position(self):

        return self.position is not None

    def current(self):

        return self.position

    # =====================================================
    # OPEN POSITION
    # =====================================================

    def open_position(self, signal, price, qty):

        if self.has_position():

            print("\nPosition already exists.")

            return False

        self.position = {

            "side": signal,

            "entry": float(price),

            "qty": qty,

            "status": "OPEN",

            "stoploss": None,

            "target": None,

            "trailing_sl": None

        }

        print("\n" + "=" * 60)
        print("POSITION OPENED")
        print("=" * 60)
        print(self.position)

        return True

    # =====================================================
    # SET SL / TARGET
    # =====================================================

    def set_levels(self, stoploss, target):

        if not self.has_position():
            return

        self.position["stoploss"] = float(stoploss)

        self.position["target"] = float(target)

        self.position["trailing_sl"] = float(stoploss)

        print("\nStopLoss :", stoploss)

        print("Target   :", target)

    # =====================================================
    # UPDATE TRAILING SL
    # =====================================================

    def update_trailing_sl(self, new_sl):

        if not self.has_position():
            return

        self.position["trailing_sl"] = float(new_sl)

    # =====================================================
    # CLOSE POSITION
    # =====================================================

    def close_position(self, exit_price, reason="Manual Exit"):

        if not self.has_position():

            return None

        side = self.position["side"]

        entry = self.position["entry"]

        qty = self.position["qty"]

        if side == "BUY":

            pnl = (exit_price - entry) * qty

        else:

            pnl = (entry - exit_price) * qty

        trade = {

            "side": side,

            "entry": round(entry, 2),

            "exit": round(exit_price, 2),

            "qty": qty,

            "reason": reason,

            "pnl": round(pnl, 2)

        }

        print("\n" + "=" * 60)
        print("POSITION CLOSED")
        print("=" * 60)
        print(trade)

        self.position = None

        return trade

    # =====================================================
    # RESET
    # =====================================================

    def reset(self):

        self.position = None