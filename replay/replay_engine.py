"""
============================================================
NIFTY AI TRADER PRO
Replay Engine
============================================================
"""

import time
from datetime import datetime

from engine.logger import get_logger
from engine.market_engine import MarketEngine
from engine.signal_engine import SignalEngine
from engine.paper_trader import PaperTrader
from engine.risk_manager import RiskManager
from engine.exit_manager import ExitManager


class ReplayEngine:
    """
    Historical Replay Engine

    Uses the production trading core for
    historical paper trading.
    """

    # =====================================================
    # INIT
    # =====================================================

    def __init__(self):

        self.logger = get_logger()

        # Core Engine

        self.market = MarketEngine()
        self.signal = SignalEngine()
        self.paper = PaperTrader()
        self.risk = RiskManager()
        self.exit = ExitManager()

        # Replay State

        self.history = None

        self.total = 0

        self.current = 0

        self.running = False

        self.paused = False

        self.speed = 0

        self.start_time = None

        # Statistics

        self.trade_count = 0

        self.win_count = 0

        self.loss_count = 0

        self.total_pnl = 0.0

        self.logger.info(
            "Replay Engine Initialized"
        )

    # =====================================================
    # LOAD HISTORY
    # =====================================================

    def load_history(self, df):

        self.history = df.reset_index(drop=True)

        self.total = len(self.history)

        self.current = 0

        self.logger.info(
            f"{self.total} candles loaded."
        )

    # =====================================================
    # SPEED
    # =====================================================

    def set_speed(self, seconds):

        self.speed = max(0, seconds)

    # =====================================================
    # START
    # =====================================================

    def start(self):

        self.running = True

        self.paused = False

        self.start_time = datetime.now()

        self.logger.info("Replay Started")

    # =====================================================
    # STOP
    # =====================================================

    def stop(self):

        self.running = False

        self.logger.info("Replay Finished")

    # =====================================================
    # PAUSE
    # =====================================================

    def pause(self):

        self.paused = True

    # =====================================================
    # RESUME
    # =====================================================

    def resume(self):

        self.paused = False
    # =====================================================
    # RUN REPLAY
    # =====================================================

    def run(self):

        if self.history is None:

            raise Exception(
                "History not loaded."
            )

        self.start()

        while (

            self.running

            and

            self.current < self.total

        ):

            if self.paused:

                time.sleep(0.1)

                continue

            candle = self.history.iloc[
                self.current
            ]

            self.process_candle(candle)

            self.current += 1

            if self.current % 100 == 0:

                print(

                    f"\rReplay : "

                    f"{self.current}/{self.total}",

                    end=""

                )

            if self.speed > 0:

                time.sleep(self.speed)

        print()

        self.stop()

    # =====================================================
    # PROCESS CANDLE
    # =====================================================

    def process_candle(self, candle):

        feed = {

            "timestamp": candle["time"],

            "price": float(
                candle["close"]
            ),

            "instrument": "NSE_INDEX|Nifty 50"

        }

        # -----------------------------------------
        # Feed Market Engine
        # -----------------------------------------

        self.market.on_tick(feed)

        if not self.market.is_ready():

            return

        indicators = self.market.get_latest_indicators()

        if indicators is None:

            return

        # -----------------------------------------
        # Generate Signal
        # -----------------------------------------

        signal = self.signal.generate(
            indicators
        )

        if signal is None:

            return

        # -----------------------------------------
        # Continue to Trade Execution
        # -----------------------------------------

        self.execute_trade(
            signal,
            candle
        )
    # =====================================================
    # EXECUTE TRADE
    # =====================================================

    def execute_trade(self, signal, candle):

        trade = self.paper.get_trade()

        # -----------------------------------------
        # Open New Trade
        # -----------------------------------------

        if not trade.active:

            allowed, reason = self.risk.can_trade(
                self.paper.trade_manager
            )

            if not allowed:
                return

            ok = False

            if signal.signal == "BUY CE":

                ok, message = self.paper.buy(
                    symbol="NIFTY",
                    qty=1,
                    entry=signal.entry,
                    stoploss=signal.stoploss,
                    target=signal.target
                )

            elif signal.signal == "BUY PE":

                ok, message = self.paper.sell(
                    symbol="NIFTY",
                    qty=1,
                    entry=signal.entry,
                    stoploss=signal.stoploss,
                    target=signal.target
                )

            if ok:

                self.trade_count += 1

                self.logger.info(
                    f"TRADE OPENED : {signal.signal}"
                )

            return

        # -----------------------------------------
        # Update Existing Trade
        # -----------------------------------------

        trade = self.paper.update(
            float(candle["close"])
        )

        if trade is None:

            return

        exit_result = self.exit.check(
            trade,
            float(candle["close"])
        )

        if exit_result:

            closed_trade = self.paper.square_off()

            if closed_trade is None:

                return

            pnl = closed_trade.pnl

            self.total_pnl += pnl

            if pnl >= 0:

                self.win_count += 1

            else:

                self.loss_count += 1

            self.risk.record_trade(pnl)

            self.logger.info(

                f"TRADE CLOSED | "

                f"PnL={pnl:.2f}"

            )

    # =====================================================
    # SUMMARY
    # =====================================================

    def summary(self):

        print("\n")

        print("=" * 60)

        print("REPLAY SUMMARY")

        print("=" * 60)

        print(f"Trades      : {self.trade_count}")

        print(f"Wins        : {self.win_count}")

        print(f"Losses      : {self.loss_count}")

        print(f"Net PnL     : {self.total_pnl:.2f}")

        if self.trade_count > 0:

            winrate = (

                self.win_count

                / self.trade_count

            ) * 100

        else:

            winrate = 0

        print(f"Win Rate    : {winrate:.2f}%")

        print("=" * 60)
