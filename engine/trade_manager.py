from dataclasses import dataclass
from datetime import datetime
from threading import RLock

from engine.logger import get_logger


@dataclass
class Trade:

    active: bool = False

    mode: str = "PAPER"

    side: str = ""

    symbol: str = ""

    qty: int = 0

    entry: float = 0.0

    ltp: float = 0.0

    stoploss: float = 0.0

    target: float = 0.0

    trailing_sl: float = 0.0

    pnl: float = 0.0

    result: str = ""

    entry_time: str = ""

    exit_time: str = ""


class TradeManager:

    def __init__(self):

        self.logger = get_logger()

        self.lock = RLock()

        self.trade = Trade()

    # =====================================================
    # STATUS
    # =====================================================

    def is_active(self):

        with self.lock:
            return self.trade.active

    # =====================================================
    # OPEN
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

        with self.lock:

            self.trade = Trade()

            self.trade.active = True

            self.trade.mode = mode

            self.trade.side = side

            self.trade.symbol = symbol

            self.trade.qty = int(qty)

            self.trade.entry = float(entry)

            self.trade.ltp = float(entry)

            self.trade.stoploss = float(stoploss)

            self.trade.target = float(target)

            self.trade.trailing_sl = float(stoploss)

            self.trade.entry_time = datetime.now().strftime("%H:%M:%S")

            self.logger.info(
                f"{mode} {side} OPEN : {symbol}"
            )

    # =====================================================
    # PRICE UPDATE
    # =====================================================

    def update_price(self, ltp):

        with self.lock:

            if not self.trade.active:
                return

            self.trade.ltp = float(ltp)

            # Option premium P&L
            self.trade.pnl = (
                self.trade.ltp - self.trade.entry
            ) * self.trade.qty

            if self.trade.ltp <= self.trade.trailing_sl:

                self.trade.result = "STOPLOSS"

                self.close_trade()

                return

            if self.trade.ltp >= self.trade.target:

                self.trade.result = "TARGET"

                self.close_trade()

                return

    # =====================================================
    # TRAILING SL
    # =====================================================

    def move_trailing_sl(self, new_sl):

        with self.lock:

            if not self.trade.active:
                return

            self.trade.trailing_sl = max(
                self.trade.trailing_sl,
                float(new_sl)
            )

    # =====================================================
    # CLOSE
    # =====================================================

    def close_trade(self):

        if not self.trade.active:
            return

        self.trade.active = False

        self.trade.exit_time = datetime.now().strftime("%H:%M:%S")

        self.logger.info(
            f"Trade Closed : {self.trade.result}"
        )

    # =====================================================
    # GET
    # =====================================================

    def get_trade(self):

        with self.lock:

            return Trade(**vars(self.trade))

    # =====================================================
    # RESET
    # =====================================================

    def reset(self):

        with self.lock:

            self.trade = Trade()

            self.logger.info(
                "Trade Manager Reset"
            )