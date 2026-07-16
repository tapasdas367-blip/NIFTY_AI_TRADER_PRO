"""
engine/risk_manager.py
NIFTY AI TRADER PRO
"""

from datetime import datetime
from threading import RLock

from engine.logger import get_logger

from config.settings import (
    MAX_TRADES_PER_DAY,
    MAX_DAILY_LOSS,
    MAX_DAILY_PROFIT,
    NO_NEW_ENTRY_AFTER,
)


class RiskManager:

    def __init__(self):

        self.logger = get_logger()

        self.lock = RLock()

        self.daily_profit = 0.0

        self.daily_loss = 0.0

        self.trade_count = 0

        self.block_reason = ""

        self.logger.info("Risk Manager Started")

    # =====================================================
    # CAN TRADE
    # =====================================================

    def can_trade(self, trade_manager):

        with self.lock:

            try:

                if trade_manager.is_active():

                    self.block_reason = "Trade already running"

                    return False, self.block_reason

                if self.trade_count >= MAX_TRADES_PER_DAY:

                    self.block_reason = "Daily trade limit reached"

                    return False, self.block_reason

                if self.daily_loss >= MAX_DAILY_LOSS:

                    self.block_reason = "Daily loss limit reached"

                    return False, self.block_reason

                if self.daily_profit >= MAX_DAILY_PROFIT:

                    self.block_reason = "Daily profit target reached"

                    return False, self.block_reason

                current = datetime.now().time()

                cutoff = datetime.strptime(
                    NO_NEW_ENTRY_AFTER,
                    "%H:%M"
                ).time()

                if current >= cutoff:

                    self.block_reason = "Entry time closed"

                    return False, self.block_reason

                self.block_reason = ""

                return True, "OK"

            except Exception as e:

                self.logger.exception(e)

                self.block_reason = str(e)

                return False, str(e)

    # =====================================================
    # RECORD TRADE
    # =====================================================

    def record_trade(self, pnl):

        with self.lock:

            self.trade_count += 1

            pnl = float(pnl)

            if pnl >= 0:

                self.daily_profit += pnl

            else:

                self.daily_loss += abs(pnl)

    # =====================================================
    # RESET
    # =====================================================

    def reset_day(self):

        with self.lock:

            self.trade_count = 0

            self.daily_profit = 0.0

            self.daily_loss = 0.0

            self.block_reason = ""

            self.logger.info(
                "Risk Manager Reset"
            )

    # =====================================================
    # STATUS
    # =====================================================

    def summary(self):

        with self.lock:

            return {

                "trades": self.trade_count,

                "profit": round(
                    self.daily_profit,
                    2
                ),

                "loss": round(
                    self.daily_loss,
                    2
                ),

                "blocked": self.block_reason != "",

                "reason": self.block_reason

            }

    def is_blocked(self):

        with self.lock:

            return self.block_reason != ""