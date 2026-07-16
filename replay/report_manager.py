import os
from datetime import datetime

import pandas as pd


class ReportManager:

    REPORT_DIR = "reports"

    def __init__(self):

        os.makedirs(
            self.REPORT_DIR,
            exist_ok=True
        )

        self.trades = []

        self.summary = {}

        self.start_date = None

        self.end_date = None

    # =====================================================
    # SET PERIOD
    # =====================================================

    def set_period(
        self,
        start_date,
        end_date
    ):

        self.start_date = start_date

        self.end_date = end_date
    # =====================================================
    # ADD TRADE
    # =====================================================

    def add_trade(self, trade):

        self.trades.append({

            "Entry Time": trade.entry_time,

            "Exit Time": trade.exit_time,

            "Side": trade.side,

            "Entry": trade.entry,

            "Exit": trade.exit,

            "StopLoss": trade.stoploss,

            "Target": trade.target,

            "Quantity": trade.qty,

            "PnL": trade.pnl,

            "Reason": trade.exit_reason,

            "Duration": trade.duration

        })

    # =====================================================
    # SAVE TRADES
    # =====================================================

    def save_trades(self):

        if len(self.trades) == 0:

            return

        df = pd.DataFrame(self.trades)

        df.to_csv(

            os.path.join(

                self.REPORT_DIR,

                "Trades.csv"

            ),

            index=False

        )
    # =====================================================
    # SUMMARY
    # =====================================================

    def generate_summary(self):

        if len(self.trades) == 0:

            return

        df = pd.DataFrame(self.trades)

        total = len(df)

        wins = len(df[df["PnL"] > 0])

        losses = len(df[df["PnL"] <= 0])

        gross_profit = df[df["PnL"] > 0]["PnL"].sum()

        gross_loss = abs(
            df[df["PnL"] < 0]["PnL"].sum()
        )

        net_profit = df["PnL"].sum()

        win_rate = round(

            (wins / total) * 100,

            2

        ) if total else 0

        profit_factor = round(

            gross_profit / gross_loss,

            2

        ) if gross_loss > 0 else 0

        self.summary = {

            "From": self.start_date,

            "To": self.end_date,

            "Total Trades": total,

            "Winning Trades": wins,

            "Losing Trades": losses,

            "Win Rate %": win_rate,

            "Gross Profit": gross_profit,

            "Gross Loss": gross_loss,

            "Net Profit": net_profit,

            "Profit Factor": profit_factor

        }

    # =====================================================
    # SAVE SUMMARY
    # =====================================================

    def save_summary(self):

        if not self.summary:

            return

        df = pd.DataFrame(

            [self.summary]

        )

        df.to_csv(

            os.path.join(

                self.REPORT_DIR,

                "Summary.csv"

            ),

            index=False

        )
    # =====================================================
    # SAVE ALL REPORTS
    # =====================================================

    def save_all(self):

        self.save_trades()

        self.generate_summary()

        self.save_summary()

        print()

        print("=" * 60)

        print("BACKTEST REPORT GENERATED")

        print("=" * 60)

        print(

            f"Trades  : {len(self.trades)}"

        )

        print(

            f"Report   : {self.REPORT_DIR}"

        )

        print("=" * 60)
