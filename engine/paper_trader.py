from engine.trade_manager import TradeManager
from engine.logger import get_logger


class PaperTrader:

    def __init__(self):

        self.logger = get_logger()

        self.trade_manager = TradeManager()

        self.logger.info("Paper Trader Started")

    # =====================================================
    # BUY
    # =====================================================

    def buy(
        self,
        symbol,
        qty,
        entry,
        stoploss,
        target,
        side="BUY CE"
    ):

        try:

            if self.trade_manager.is_active():
                return False, "Trade already active"

            self.trade_manager.open_trade(

                mode="PAPER",

                side=side,

                symbol=symbol,

                qty=qty,

                entry=entry,

                stoploss=stoploss,

                target=target

            )

            self.logger.info(
                f"PAPER {side} : {symbol}"
            )

            return True, "Paper Trade Executed"

        except Exception as e:

            self.logger.exception(e)

            return False, str(e)

    # =====================================================
    # SELL
    # =====================================================

    def sell(
        self,
        symbol,
        qty,
        entry,
        stoploss,
        target
    ):

        return self.buy(

            symbol=symbol,

            qty=qty,

            entry=entry,

            stoploss=stoploss,

            target=target,

            side="BUY PE"

        )

    # =====================================================
    # UPDATE PRICE
    # =====================================================

    def update(self, ltp):

        try:

            self.trade_manager.update_price(ltp)

            return self.trade_manager.get_trade()

        except Exception as e:

            self.logger.exception(e)

            return None

    # =====================================================
    # TRAILING STOPLOSS
    # =====================================================

    def trail_sl(self, new_sl):

        try:

            self.trade_manager.move_trailing_sl(new_sl)

        except Exception as e:

            self.logger.exception(e)

    # =====================================================
    # SQUARE OFF
    # =====================================================

    def square_off(self):

        try:

            trade = self.trade_manager.get_trade()

            self.trade_manager.close_trade()

            self.logger.info(
                "Paper Trade Closed"
            )

            return trade

        except Exception as e:

            self.logger.exception(e)

            return None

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

        try:

            if self.trade_manager.is_active():

                self.trade_manager.close_trade()

            self.logger.info(
                "Paper Trader Reset"
            )

        except Exception as e:

            self.logger.exception(e)