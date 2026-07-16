from threading import RLock

from engine.logger import get_logger
from engine.trade_manager import Trade


class PositionManager:

    def __init__(self):

        self.logger = get_logger()

        self.lock = RLock()

        self.position = None

        self.logger.info("Position Manager Started")

    # =====================================================
    # OPEN POSITION
    # =====================================================

    def open(self, trade: Trade):

        with self.lock:

            self.position = Trade(**vars(trade))

            self.logger.info(
                f"Position Opened : {trade.symbol}"
            )

    # =====================================================
    # CLOSE POSITION
    # =====================================================

    def close(self):

        with self.lock:

            self.position = None

            self.logger.info(
                "Position Closed"
            )

    # =====================================================
    # STATUS
    # =====================================================

    def is_open(self):

        with self.lock:

            return self.position is not None

    # =====================================================
    # GET POSITION
    # =====================================================

    def get(self):

        with self.lock:

            if self.position is None:
                return None

            return Trade(**vars(self.position))

    # =====================================================
    # HELPERS
    # =====================================================

    def side(self):

        with self.lock:

            if self.position is None:
                return None

            return self.position.side

    def entry(self):

        with self.lock:

            if self.position is None:
                return None

            return self.position.entry

    def stoploss(self):

        with self.lock:

            if self.position is None:
                return None

            return self.position.stoploss

    def target(self):

        with self.lock:

            if self.position is None:
                return None

            return self.position.target

    def quantity(self):

        with self.lock:

            if self.position is None:
                return 0

            return self.position.qty

    # =====================================================
    # UPDATE
    # =====================================================

    def update_stoploss(self, sl):

        with self.lock:

            if self.position is None:
                return

            self.position.stoploss = float(sl)

    def update_target(self, target):

        with self.lock:

            if self.position is None:
                return

            self.position.target = float(target)

    # =====================================================
    # RESET
    # =====================================================

    def reset(self):

        with self.lock:

            self.position = None

            self.logger.info(
                "Position Manager Reset"
            )