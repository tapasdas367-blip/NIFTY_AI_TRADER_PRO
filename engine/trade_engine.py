class TradeEngine:

    def __init__(self):

        self.active_trade = None

    def open_trade(self, order):

        self.active_trade = order

    def monitor(self, ltp):

        if self.active_trade is None:
            return None

        side = self.active_trade["side"]

        sl = self.active_trade["sl"]

        target = self.active_trade["target"]

        # BUY Trade
        if side == "BUY":

            if ltp <= sl:

                self.active_trade["status"] = "STOPLOSS"

                self.active_trade["exit"] = ltp

                return self.active_trade

            if ltp >= target:

                self.active_trade["status"] = "TARGET"

                self.active_trade["exit"] = ltp

                return self.active_trade

        # SELL Trade
        if side == "SELL":

            if ltp >= sl:

                self.active_trade["status"] = "STOPLOSS"

                self.active_trade["exit"] = ltp

                return self.active_trade

            if ltp <= target:

                self.active_trade["status"] = "TARGET"

                self.active_trade["exit"] = ltp

                return self.active_trade

        return None

    def close_trade(self):

        trade = self.active_trade

        self.active_trade = None

        return trade