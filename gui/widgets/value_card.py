# gui/widgets/value_card.py

from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QVBoxLayout,
)

from PySide6.QtCore import Qt

from gui.styles import PANEL_COLOR, BORDER_COLOR


class ValueCard(QWidget):

    def __init__(self, title, value="--"):
        super().__init__()

        self.setStyleSheet(f"""
        QWidget {{
            background:{PANEL_COLOR};
            border:1px solid {BORDER_COLOR};
            border-radius:8px;
        }}
        """)

        layout = QVBoxLayout(self)

        self.title = QLabel(title)
        self.title.setAlignment(Qt.AlignCenter)

        self.value = QLabel(value)
        self.value.setAlignment(Qt.AlignCenter)
        self.value.setStyleSheet("""
            font-size:20px;
            font-weight:bold;
            color:#00E676;
        """)

        layout.addWidget(self.title)
        layout.addWidget(self.value)

def setValue(self, value):

    self.value.setText(str(value))

    text = str(value).upper()

    if text in ("OPEN", "CONNECTED", "BUY CE", "BUY PE"):
        color = "#00E676"

    elif text in ("CLOSED", "DISCONNECTED", "SELL", "ERROR"):
        color = "#FF5252"

    else:
        color = "#FFFFFF"

    self.value.setStyleSheet(f"""
        font-size:20px;
        font-weight:bold;
        color:{color};
    """)