from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QPushButton,
)

from PySide6.QtCore import QTimer

from broker.upstox_client import UpstoxBroker

from gui.styles import MAIN_STYLE

from gui.panels.market_panel import MarketPanel
from gui.panels.strategy_panel import StrategyPanel
from gui.panels.signal_panel import SignalPanel
from gui.panels.trade_panel import TradePanel
from gui.panels.summary_panel import SummaryPanel
from gui.panels.log_panel import LogPanel


class Dashboard(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("NIFTY AI TRADER PRO")
        self.resize(1300, 800)

        self.broker = UpstoxBroker()

        self.setStyleSheet(MAIN_STYLE)

        central = QWidget()
        self.setCentralWidget(central)

        root = QVBoxLayout(central)

        # -------------------------
        # Panels
        # -------------------------

        self.marketPanel = MarketPanel()
        self.strategyPanel = StrategyPanel()

        middle = QHBoxLayout()

        self.signalPanel = SignalPanel()
        self.tradePanel = TradePanel()

        middle.addWidget(self.signalPanel)
        middle.addWidget(self.tradePanel)

        self.summaryPanel = SummaryPanel()

        self.logPanel = LogPanel()

        root.addWidget(self.marketPanel)
        root.addWidget(self.strategyPanel)
        root.addLayout(middle)
        root.addWidget(self.summaryPanel)
        root.addWidget(self.logPanel)

        # -------------------------
        # Buttons
        # -------------------------

        buttons = QHBoxLayout()

        self.btnConnect = QPushButton("Connect")
        self.btnPaper = QPushButton("Paper")
        self.btnAuto = QPushButton("Auto")
        self.btnStop = QPushButton("Stop")
        self.btnExit = QPushButton("Exit")

        buttons.addWidget(self.btnConnect)
        buttons.addWidget(self.btnPaper)
        buttons.addWidget(self.btnAuto)
        buttons.addWidget(self.btnStop)
        buttons.addStretch()
        buttons.addWidget(self.btnExit)

        root.addLayout(buttons)

        # -------------------------
        # Timers
        # -------------------------

        self.marketTimer = QTimer()
        self.marketTimer.timeout.connect(self.update_market)
        self.marketTimer.start(1000)

        self.strategyTimer = QTimer()
        self.strategyTimer.timeout.connect(self.update_strategy)
        self.strategyTimer.start(5000)

        self.btnExit.clicked.connect(self.close)