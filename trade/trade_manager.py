from datetime import datetime


class TradeManager:

    def __init__(self):

        self.active_trade = None
        self.closed_trades = []

    # ==================================================
    # OPEN TRADE
    # ==================================================

    def open_trade(self, order):

        if order is None:
            return False

        if self.active_trade is not None:
            return False

        order["OPEN_TIME"] = datetime.now()
        order["STATUS"] = "OPEN"

        # Safety defaults
        order.setdefault("atr", 20.0)
        order.setdefault("LIVE_PNL", 0.0)

        self.active_trade = order

        return True

    # ==================================================
    # UPDATE TRADE
    # ==================================================

    def update(self, price):

        if self.active_trade is None:
            return None

        trade = self.active_trade

        atr = max(float(trade.get("atr", 20.0)), 0.01)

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

            # Trailing Stop
            if move >= atr:

                new_sl = round(price - atr, 2)

                if new_sl > trade["sl"]:
                    trade["sl"] = new_sl

            # Stop Loss
            if price <= trade["sl"]:
                return self.close_trade(price, "STOPLOSS")

            # Target
            if price >= trade["target"]:
                return self.close_trade(price, "TARGET")

        # --------------------------------------
        # SELL TRADE
        # --------------------------------------

        else:

            move = trade["entry"] - price

            # Trailing Stop
            if move >= atr:

                new_sl = round(price + atr, 2)

                if new_sl < trade["sl"]:
                    trade["sl"] = new_sl

            # Stop Loss
            if price >= trade["sl"]:
                return self.close_trade(price, "STOPLOSS")

            # Target
            if price <= trade["target"]:
                return self.close_trade(price, "TARGET")

        return None

    # ==================================================
    # CLOSE TRADE
    # ==================================================

    def close_trade(self, exit_price, reason):

        if self.active_trade is None:
            return None

        trade = self.active_trade

        trade["EXIT"] = round(exit_price, 2)
        trade["CLOSE_TIME"] = datetime.now()
        trade["EXIT_REASON"] = reason
        trade["STATUS"] = "CLOSED"

        if trade["side"] == "BUY":
            pnl = exit_price - trade["entry"]
        else:
            pnl = trade["entry"] - exit_price

        trade["PNL"] = round(pnl, 2)

        self.closed_trades.append(trade)

        self.active_trade = None

        return trade

    # ==================================================
    # ACTIVE TRADE
    # ==================================================

    def get_active_trade(self):

        return self.active_trade

    # ==================================================
    # CLOSED TRADES
    # ==================================================

    def get_closed_trades(self):

        return self.closed_trades

    # ==================================================
    # RESET
    # ==================================================

    def reset(self):

        self.active_trade = None
        self.closed_trades = []