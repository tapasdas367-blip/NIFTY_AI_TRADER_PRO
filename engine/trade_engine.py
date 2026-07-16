from engine.logger import get_logger
from engine.trade_manager import TradeManager


class TradeEngine:

    def __init__(self):

        self.logger = get_logger()

        self.trade_manager = TradeManager()

        self.logger.info("Trade Engine Started")

    # =====================================================
    # OPEN TRADE
    # =====================================================

    def open_trade(
        self,
        mode,
        side,
        symbol,
        qty,
        entry,
        stoploss,
        target,
    ):

        if self.trade_manager.is_active():

            return False

        self.trade_manager.open_trade(

            mode=mode,

            side=side,

            symbol=symbol,

            qty=qty,

            entry=entry,

            stoploss=stoploss,

            target=target

        )

        return True

    # =====================================================
    # UPDATE PRICE
    # =====================================================

    def update(self, ltp):

        self.trade_manager.update_price(ltp)

        return self.trade_manager.get_trade()

    # =====================================================
    # TRAILING STOPLOSS
    # =====================================================

    def trail_sl(self, new_sl):

        self.trade_manager.move_trailing_sl(new_sl)

    # =====================================================
    # CLOSE
    # =====================================================

    def close_trade(self):

        trade = self.trade_manager.get_trade()

        self.trade_manager.close_trade()

        return trade

    # =====================================================
    # STATUS
    # =====================================================

    def is_active(self):

        return self.trade_manager.is_active()

    def get_trade(self):

        return self.trade_manager.get_trade()

    # =====================================================
    # RESET
    # =====================================================

    def reset(self):

        self.trade_manager.reset()

        self.logger.info(
            "Trade Engine Reset"
        )