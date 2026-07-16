"""
============================================================
NIFTY AI TRADER PRO
Historical Replay Runner
============================================================
"""

import sys
import logging
from datetime import datetime

from data.history_loader import HistoryLoader
from replay.replay_engine import ReplayEngine


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("ReplayRunner")


class ReplayRunner:

    def __init__(self):

        self.loader = HistoryLoader()

        self.engine = ReplayEngine()

        self.instrument = "NSE_INDEX|Nifty 50"

        logger.info(
            "Replay Runner Initialized"
        )

    # =====================================================
    # USER INPUT
    # =====================================================

    def get_user_input(self):

        print("\n" + "=" * 60)
        print("NIFTY AI TRADER PRO")
        print("Historical Paper Trading")
        print("=" * 60)

        from_date = input(
            "From Date (YYYY-MM-DD): "
        ).strip()

        to_date = input(
            "To Date   (YYYY-MM-DD): "
        ).strip()

        try:

            datetime.strptime(
                from_date,
                "%Y-%m-%d"
            )

            datetime.strptime(
                to_date,
                "%Y-%m-%d"
            )

        except ValueError:

            print("\nInvalid date format.")

            sys.exit(1)

        return from_date, to_date
    # =====================================================
    # LOAD HISTORY
    # =====================================================

    def load_history(
        self,
        from_date,
        to_date
    ):

        logger.info(
            f"Loading history : {from_date} -> {to_date}"
        )

        df = self.loader.load_history(
            instrument_key=self.instrument,
            from_date=from_date,
            to_date=to_date
        )

        if df is None or len(df) == 0:

            logger.error(
                "No historical data found."
            )

            sys.exit(1)

        logger.info(
            f"{len(df)} candles loaded."
        )

        return df

    # =====================================================
    # RUN
    # =====================================================

    def run(self):

        from_date, to_date = self.get_user_input()

        history = self.load_history(
            from_date,
            to_date
        )

        print("\nHistory Loaded")
        print("Rows :", len(history))
        print("First :", history.iloc[0]["time"])
        print("Last  :", history.iloc[-1]["time"])

        self.engine.load_history(
            history
        )

        print("\nStarting Replay...\n")

        self.engine.run()

        self.engine.summary()


# =====================================================
# MAIN
# =====================================================

def main():

    runner = ReplayRunner()

    runner.run()


if __name__ == "__main__":

    main()