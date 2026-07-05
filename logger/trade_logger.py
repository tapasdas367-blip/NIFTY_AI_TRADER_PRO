import csv
import os
from datetime import datetime


class TradeLogger:

    def __init__(self, filename="trade_logs.csv"):

        self.filename = filename

        if not os.path.exists(self.filename):

            with open(self.filename, "w", newline="") as f:

                writer = csv.writer(f)

                writer.writerow([
                    "Date",
                    "Open Time",
                    "Close Time",
                    "Side",
                    "Entry",
                    "Exit",
                    "StopLoss",
                    "Target",
                    "PnL",
                    "Exit Reason"
                ])

    # ==========================================
    # SAVE CLOSED TRADE
    # ==========================================
    def log_trade(self, trade):

        with open(self.filename, "a", newline="") as f:

            writer = csv.writer(f)

            writer.writerow([

                datetime.now().strftime("%Y-%m-%d"),

                trade.get("OPEN_TIME", ""),

                trade.get("CLOSE_TIME", ""),

                trade.get("side", ""),

                trade.get("entry", ""),

                trade.get("EXIT", ""),

                trade.get("sl", ""),

                trade.get("target", ""),

                trade.get("PNL", ""),

                trade.get("EXIT_REASON", "")

            ])