from PySide6.QtWidgets import (
    QFrame,
    QGridLayout,
    QLabel,
)

from PySide6.QtCore import Qt
from datetime import datetime

from gui.widgets.value_card import ValueCard


class MarketPanel(QFrame):

    def __init__(self):
        super().__init__()

        self.setObjectName("MarketPanel")

        layout = QGridLayout(self)
        layout.setSpacing(10)

        self.nifty = ValueCard("NIFTY", "--")
        self.atm_ce = ValueCard("ATM CE", "--")
        self.atm_pe = ValueCard("ATM PE", "--")
        self.market = ValueCard("MARKET", "--")
        self.broker = ValueCard("BROKER", "--")
        self.clock = ValueCard("TIME", "--:--:--")

        layout.addWidget(self.nifty, 0, 0)
        layout.addWidget(self.atm_ce, 0, 1)
        layout.addWidget(self.atm_pe, 0, 2)

        layout.addWidget(self.market, 1, 0)
        layout.addWidget(self.broker, 1, 1)
        layout.addWidget(self.clock, 1, 2)

    # ---------- Update Functions ----------

    def update_clock(self):
        self.clock.setValue(
            datetime.now().strftime("%H:%M:%S")
        )

    def update_market(
        self,
        nifty,
        atm_ce,
        atm_pe,
        market_open,
        broker_connected,
    ):

        self.nifty.setValue(f"{nifty:.2f}")

        self.atm_ce.setValue(atm_ce)

        self.atm_pe.setValue(atm_pe)

        self.market.setValue(
            "OPEN" if market_open else "CLOSED"
        )

        self.broker.setValue(
            "CONNECTED"
            if broker_connected
            else "DISCONNECTED"
        )