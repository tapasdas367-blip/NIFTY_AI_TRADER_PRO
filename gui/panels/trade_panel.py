from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QGridLayout,
)

from PySide6.QtCore import Qt


class TradePanel(QFrame):

    def __init__(self):
        super().__init__()

        self.setObjectName("TradePanel")

        layout = QGridLayout(self)

        labels = [
            "Status",
            "Entry",
            "LTP",
            "Stop Loss",
            "Target",
            "P&L",
        ]

        self.values = {}

        for row, text in enumerate(labels):

            lbl = QLabel(text)

            value = QLabel("--")
            value.setAlignment(Qt.AlignRight)
            value.setStyleSheet("""
                font-size:14px;
                font-weight:bold;
            """)

            layout.addWidget(lbl, row, 0)
            layout.addWidget(value, row, 1)

            self.values[text] = value

    # ---------------------------------------------------

    def update_trade(
        self,
        status="WAIT",
        entry=None,
        ltp=None,
        stoploss=None,
        target=None,
        pnl=None,
    ):

        self.values["Status"].setText(status)

        self.values["Entry"].setText(
            "--" if entry is None else f"{entry:.2f}"
        )

        self.values["LTP"].setText(
            "--" if ltp is None else f"{ltp:.2f}"
        )

        self.values["Stop Loss"].setText(
            "--" if stoploss is None else f"{stoploss:.2f}"
        )

        self.values["Target"].setText(
            "--" if target is None else f"{target:.2f}"
        )

        if pnl is None:
            self.values["P&L"].setText("--")
            self.values["P&L"].setStyleSheet("font-weight:bold;")
        else:
            self.values["P&L"].setText(f"₹ {pnl:.2f}")

            if pnl >= 0:
                color = "#00E676"
            else:
                color = "#FF5252"

            self.values["P&L"].setStyleSheet(f"""
                color:{color};
                font-size:14px;
                font-weight:bold;
            """)

        # Status Color
        if status == "RUNNING":
            self.values["Status"].setStyleSheet("""
                color:#00E676;
                font-weight:bold;
            """)

        elif status == "CLOSED":
            self.values["Status"].setStyleSheet("""
                color:#FF5252;
                font-weight:bold;
            """)

        else:
            self.values["Status"].setStyleSheet("""
                color:#FFC107;
                font-weight:bold;
            """)

    # ---------------------------------------------------

    def clear(self):

        self.update_trade()