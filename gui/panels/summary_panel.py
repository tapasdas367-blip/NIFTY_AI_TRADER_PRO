from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QGridLayout,
)

from PySide6.QtCore import Qt


class SummaryPanel(QFrame):

    def __init__(self):
        super().__init__()

        self.setObjectName("SummaryPanel")

        layout = QGridLayout(self)

        fields = [
            "Trades",
            "Wins",
            "Losses",
            "Win Rate",
            "Net Profit",
        ]

        self.values = {}

        for row, field in enumerate(fields):

            lbl = QLabel(field)

            value = QLabel("--")
            value.setAlignment(Qt.AlignRight)
            value.setStyleSheet("""
                font-size:14px;
                font-weight:bold;
            """)

            layout.addWidget(lbl, row, 0)
            layout.addWidget(value, row, 1)

            self.values[field] = value

    # ----------------------------------------------------

    def update_summary(
        self,
        trades=0,
        wins=0,
        losses=0,
        profit=0.0,
    ):

        win_rate = 0

        if trades > 0:
            win_rate = (wins / trades) * 100

        self.values["Trades"].setText(str(trades))
        self.values["Wins"].setText(str(wins))
        self.values["Losses"].setText(str(losses))
        self.values["Win Rate"].setText(f"{win_rate:.1f}%")
        self.values["Net Profit"].setText(f"₹ {profit:.2f}")

        # Profit Color
        if profit >= 0:
            color = "#00E676"
        else:
            color = "#FF5252"

        self.values["Net Profit"].setStyleSheet(f"""
            color:{color};
            font-size:14px;
            font-weight:bold;
        """)

    # ----------------------------------------------------

    def clear(self):

        self.update_summary()