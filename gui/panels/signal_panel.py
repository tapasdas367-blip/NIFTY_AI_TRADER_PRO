from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QVBoxLayout,
    QListWidget,
    QListWidgetItem,
)

from PySide6.QtCore import Qt


class SignalPanel(QFrame):

    def __init__(self):
        super().__init__()

        self.setObjectName("SignalPanel")

        layout = QVBoxLayout(self)

        # Signal
        self.lblSignal = QLabel("WAIT")
        self.lblSignal.setAlignment(Qt.AlignCenter)
        self.lblSignal.setStyleSheet("""
            font-size:24px;
            font-weight:bold;
            color:orange;
        """)

        # Confidence
        self.lblConfidence = QLabel("Confidence : 0%")
        self.lblConfidence.setAlignment(Qt.AlignCenter)
        self.lblConfidence.setStyleSheet("""
            font-size:16px;
            font-weight:bold;
        """)

        # Reasons
        self.reasonList = QListWidget()
        self.reasonList.setMinimumHeight(140)

        layout.addWidget(self.lblSignal)
        layout.addWidget(self.lblConfidence)
        layout.addWidget(self.reasonList)

    # -------------------------------------------------
    # Update Signal
    # -------------------------------------------------

    def update_signal(
        self,
        signal="WAIT",
        confidence=0,
        reasons=None,
    ):

        if reasons is None:
            reasons = []

        self.lblSignal.setText(signal)
        self.lblConfidence.setText(
            f"Confidence : {confidence}%"
        )

        # Color
        if signal == "BUY CE":
            color = "#00E676"

        elif signal == "BUY PE":
            color = "#FF5252"

        else:
            color = "#FFC107"

        self.lblSignal.setStyleSheet(f"""
            font-size:24px;
            font-weight:bold;
            color:{color};
        """)

        self.reasonList.clear()

        for r in reasons:
            QListWidgetItem("✔ " + r, self.reasonList)

    # -------------------------------------------------

    def clear(self):

        self.update_signal(
            "WAIT",
            0,
            []
        )