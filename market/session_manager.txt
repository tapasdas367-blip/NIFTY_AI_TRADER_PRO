from datetime import datetime, time


class MarketSessionManager:

    MARKET_OPEN = time(9, 15)
    NO_NEW_ENTRY = time(15, 15)
    MARKET_CLOSE = time(15, 30)

    def __init__(self):
        pass

    def is_weekend(self):
        return datetime.now().weekday() >= 5

    def market_open(self):
        now = datetime.now().time()

        if self.is_weekend():
            return False

        return self.MARKET_OPEN <= now < self.MARKET_CLOSE

    def allow_new_trade(self):
        now = datetime.now().time()

        if self.is_weekend():
            return False

        return self.MARKET_OPEN <= now < self.NO_NEW_ENTRY

    def force_exit(self):
        now = datetime.now().time()

        if self.is_weekend():
            return False

        return now >= self.NO_NEW_ENTRY

    def status(self):

        return {
            "market_open": self.market_open(),
            "allow_trade": self.allow_new_trade(),
            "force_exit": self.force_exit()
        }