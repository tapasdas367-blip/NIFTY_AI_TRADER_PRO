"""
engine/exit_manager.py
NIFTY AI TRADER PRO
"""

from engine.logger import get_logger
from engine.trade_manager import Trade


class ExitManager:

    def __init__(self):

        self.logger = get_logger()

        self.logger.info("Exit Manager Started")

    # =====================================================
    # CHECK EXIT
    # =====================================================

    def check(self, trade: Trade, live_price):

        try:

            if trade is None:
                return None

            if not trade.active:
                return None

            live_price = float(live_price)

            if live_price <= 0:
                return None

            # -----------------------------------
            # TARGET
            # -----------------------------------

            if live_price >= trade.target:

                return {

                    "exit": True,

                    "reason": "TARGET",

                    "price": live_price

                }

            # -----------------------------------
            # STOPLOSS
            # -----------------------------------

            if live_price <= trade.trailing_sl:

                return {

                    "exit": True,

                    "reason": "STOPLOSS",

                    "price": live_price

                }

            return None

        except Exception as e:

            self.logger.exception(e)

            return None

    # =====================================================
    # MANUAL EXIT
    # =====================================================

    def manual_exit(self, trade: Trade, live_price):

        if trade is None:
            return None

        return {

            "exit": True,

            "reason": "MANUAL",

            "price": float(live_price)

        }