from datetime import datetime

from PySide6.QtWidgets import (
    QFrame,
    QVBoxLayout,
    QTextEdit,
    QPushButton,
    QHBoxLayout,
)


class LogPanel(QFrame):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout(self)

        self.logBox = QTextEdit()
        self.logBox.setReadOnly(True)

        self.logBox.setStyleSheet("""
        QTextEdit{
            background:#1E1E1E;
            color:white;
            border:1px solid #3A3A3A;
            font-family:Consolas;
            font-size:11pt;
        }
        """)

        layout.addWidget(self.logBox)

        bottom = QHBoxLayout()

        self.btnClear = QPushButton("Clear Log")
        self.btnClear.clicked.connect(self.logBox.clear)

        bottom.addStretch()
        bottom.addWidget(self.btnClear)

        layout.addLayout(bottom)

    # -------------------------------------------------

    def write(self, level, message):

        time = datetime.now().strftime("%H:%M:%S")

        colors = {
            "INFO": "#42A5F5",
            "SIGNAL": "#FFC107",
            "ORDER": "#FFFFFF",
            "SUCCESS": "#00E676",
            "WARNING": "#FFA726",
            "ERROR": "#FF5252",
        }

        color = colors.get(level, "#FFFFFF")

        self.logBox.append(
            f'<span style="color:gray">{time}</span> '
            f'<span style="color:{color}"><b>{level}</b></span> '
            f'{message}'
        )

        cursor = self.logBox.textCursor()
        cursor.movePosition(cursor.End)
        self.logBox.setTextCursor(cursor)

    # -------------------------------------------------

    def info(self, msg):
        self.write("INFO", msg)

    def signal(self, msg):
        self.write("SIGNAL", msg)

    def order(self, msg):
        self.write("ORDER", msg)

    def success(self, msg):
        self.write("SUCCESS", msg)

    def warning(self, msg):
        self.write("WARNING", msg)

    def error(self, msg):
        self.write("ERROR", msg)