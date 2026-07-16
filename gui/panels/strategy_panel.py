from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QLabel,
)

from gui.widgets.status_label import StatusLabel


class StrategyPanel(QFrame):

    def __init__(self):
        super().__init__()

        self.setObjectName("StrategyPanel")

        layout = QGridLayout(self)

        self.items = {}

        indicators = [
            "EMA",
            "Heikin Ashi",
            "MACD",
            "VWAP",
            "Volume",
        ]

        for row, name in enumerate(indicators):

            lbl = QLabel(name)

            status = StatusLabel()

            layout.addWidget(lbl, row, 0)
            layout.addWidget(status, row, 1)

            self.items[name] = status

    # -----------------------------
    # Update Functions
    # -----------------------------

    def update_status(
        self,
        ema=False,
        heikin=False,
        macd=False,
        vwap=False,
        volume=False,
    ):

        self._set("EMA", ema)
        self._set("Heikin Ashi", heikin)
        self._set("MACD", macd)
        self._set("VWAP", vwap)
        self._set("Volume", volume)

    def _set(self, key, state):

        if state:
            self.items[key].set_ok("✔")
        else:
            self.items[key].set_bad("✖")

    def reset(self):

        for item in self.items.values():
            item.set_wait("...")