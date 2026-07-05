from datetime import datetime


class TradeManager:

    def __init__(self):

        self.active_trade = None
        self.closed_trades = []

    # ==========================================
    # OPEN TRADE
    # ==========================================
    def open_trade(self, order):

        if self.active_trade is not None:
            return False

        order["OPEN_TIME"] = datetime.now()
        order["STATUS"] = "OPEN"

        self.active_trade = order

        return True

    # ==========================================
    # UPDATE TRADE
    # ==========================================
    def update(self, price):

        if self.active_trade is None:
            return None

        trade = self.active_trade

        # --------------------------------------
        # LIVE PNL
        # --------------------------------------

        if trade["side"] == "BUY":
            trade["LIVE_PNL"] = round(price - trade["entry"], 2)
        else:
            trade["LIVE_PNL"] = round(trade["entry"] - price, 2)

        # --------------------------------------
        # BUY TRADE
        # --------------------------------------

        if trade["side"] == "BUY":

            move = price - trade["entry"]

            if move > trade["atr"]:

                new_sl = round(price - trade["atr"], 2)

                if new_sl > trade["sl"]:
                    trade["sl"] = new_sl

            if price <= trade["sl"]:
                return self.close_trade(price, "STOPLOSS")

            if price >= trade["target"]:
                return self.close_trade(price, "TARGET")

        # --------------------------------------
        # SELL TRADE
        # --------------------------------------

        else:

            move = trade["entry"] - price

            if move > trade["atr"]:

                new_sl = round(price + trade["atr"], 2)

                if new_sl < trade["sl"]:
                    trade["sl"] = new_sl

            if price >= trade["sl"]:
                return self.close_trade(price, "STOPLOSS")

            if price <= trade["target"]:
                return self.close_trade(price, "TARGET")

        return None

    # ==========================================
    # CLOSE TRADE
    # ==========================================
    def close_trade(self, exit_price, reason):

        trade = self.active_trade

        trade["EXIT"] = round(exit_price, 2)
        trade["CLOSE_TIME"] = datetime.now()
        trade["EXIT_REASON"] = reason
        trade["STATUS"] = "CLOSED"

        if trade["side"] == "BUY":
            trade["PNL"] = round(exit_price - trade["entry"], 2)
        else:
            trade["PNL"] = round(trade["entry"] - exit_price, 2)

        self.closed_trades.append(trade)

        self.active_trade = None

        return trade

    # ==========================================
    def get_active_trade(self):

        return self.active_trade

    # ==========================================
    def get_closed_trades(self):

        return self.closed_trades