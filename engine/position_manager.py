class PositionManager:

    def __init__(self):

        self.position = None

    # =====================================================
    # OPEN POSITION
    # =====================================================

    def open(self, trade):

        self.position = trade

    # =====================================================

    def close(self):

        self.position = None

    # =====================================================

    def is_open(self):

        return self.position is not None

    # =====================================================

    def get(self):

        return self.position

    # =====================================================

    def direction(self):

        if self.position is None:
            return None

        return self.position["direction"]

    # =====================================================

    def entry(self):

        if self.position is None:
            return None

        return self.position["entry"]

    # =====================================================

    def stoploss(self):

        if self.position is None:
            return None

        return self.position["stop_loss"]

    # =====================================================

    def target(self):

        if self.position is None:
            return None

        return self.position["target"]

    # =====================================================

    def quantity(self):

        if self.position is None:
            return 0

        return self.position["quantity"]

    # =====================================================

    def update_stoploss(self, sl):

        if self.position is None:
            return

        self.position["stop_loss"] = sl

    # =====================================================

    def update_target(self, target):

        if self.position is None:
            return

        self.position["target"] = target

    # =====================================================

    def reset(self):

        self.position = None