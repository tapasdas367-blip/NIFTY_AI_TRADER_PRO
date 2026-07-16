# gui/widgets/status_label.py

from PySide6.QtWidgets import QLabel
from PySide6.QtCore import Qt

from gui.styles import STATUS_OK, STATUS_BAD, STATUS_WAIT


class StatusLabel(QLabel):
    """
    Reusable status indicator.

    Examples:
        status.set_ok()
        status.set_bad()
        status.set_wait()
    """

    def __init__(self, text="WAIT"):
        super().__init__(text)

        self.setAlignment(Qt.AlignCenter)
        self.setMinimumWidth(90)
        self.set_wait()

    def set_ok(self, text="✔"):
        self.setText(text)
        self.setStyleSheet(STATUS_OK)

    def set_bad(self, text="✖"):
        self.setText(text)
        self.setStyleSheet(STATUS_BAD)

    def set_wait(self, text="WAIT"):
        self.setText(text)
        self.setStyleSheet(STATUS_WAIT)