from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QGridLayout,
    QLabel,
    QPushButton,
)

from PySide6.QtCore import Qt, QTimer
from datetime import datetime

from broker.upstox_client import UpstoxBroker


class Dashboard(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("NIFTY AI TRADER PRO")
        self.resize(1200, 700)

        self.broker = UpstoxBroker()

        central = QWidget()
        self.setCentralWidget(central)

        layout = QVBoxLayout(central)

        title = QLabel("NIFTY AI TRADER PRO")
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet(
            "font-size:24pt; font-weight:bold; color:#00ff66;"
        )

        layout.addWidget(title)

        grid = QGridLayout()

        self.lblNifty = QLabel("--")
        self.lblBank = QLabel("--")
        self.lblSignal = QLabel("WAIT")
        self.lblStatus = QLabel("CONNECTING")
        self.lblClock = QLabel("--:--:--")

        items = [
            ("NIFTY 50", self.lblNifty),
            ("BANK NIFTY", self.lblBank),
            ("SIGNAL", self.lblSignal),
            ("STATUS", self.lblStatus),
            ("TIME", self.lblClock),
        ]

        row = 0

        for text, label in items:

            left = QLabel(text)
            left.setStyleSheet(
                "font-size:14pt;font-weight:bold;"
            )

            label.setStyleSheet(
                "font-size:14pt;color:#00ff66;"
            )

            grid.addWidget(left, row, 0)
            grid.addWidget(label, row, 1)

            row += 1

        layout.addLayout(grid)

        self.btnRefresh = QPushButton("Refresh")
        self.btnRefresh.clicked.connect(self.refresh_data)

        layout.addWidget(self.btnRefresh)

        self.timer = QTimer()
        self.timer.timeout.connect(self.refresh_data)
        self.timer.start(3000)

        self.refresh_data()

    def refresh_data(self):

        self.lblClock.setText(
            datetime.now().strftime("%H:%M:%S")
        )

        try:

            nifty = self.broker.get_ltp("NSE_INDEX|Nifty 50")

            print("LTP Returned:", nifty)

            if nifty is not None:
                self.lblNifty.setText(str(nifty))
                self.lblStatus.setText("CONNECTED")
            else:
                self.lblStatus.setText("ERROR")

        except Exception as e:

            print("Dashboard Error:", e)
            self.lblStatus.setText("ERROR")