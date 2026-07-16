from datetime import datetime

from engine.logger import get_logger
from engine.market_engine import MarketEngine
from engine.signal_engine import SignalEngine
from engine.paper_trader import PaperTrader
from engine.risk_manager import RiskManager
from engine.exit_manager import ExitManager


class LiveFeed:

    def __init__(self):

        self.logger = get_logger()

        self.market = MarketEngine()

        self.signal = SignalEngine()

        self.paper = PaperTrader()

        self.risk = RiskManager()

        self.exit = ExitManager()

        self.last_signal = "WAIT"

        self.last_price = 0.0

        self.logger.info(
            "Live Feed Started"
        )
    # =====================================================
    # RECEIVE LIVE TICK
    # =====================================================

    def on_price(self, feed):

        try:

            if not isinstance(feed, dict):
                return

            if feed.get("timestamp") is None:

                feed["timestamp"] = datetime.now()

            self.last_price = float(
                feed.get("price", 0)
            )

            # -----------------------------------------
            # Update Market Engine
            # -----------------------------------------

            self.market.on_tick(feed)

            # -----------------------------------------
            # Wait until indicators are ready
            # -----------------------------------------

            if not self.market.is_ready():
                return

            data = self.market.get_latest_indicators()

            if data is None:
                return

            # -----------------------------------------
            # Generate Signal
            # -----------------------------------------

            signal = self.signal.generate(data)

            self.last_signal = signal.signal

            self.logger.info(

                f"{signal.signal} | "

                f"Confidence={signal.confidence}% | "

                f"Price={data['price']:.2f}"

            )

            # -----------------------------------------
            # Risk Check
            # -----------------------------------------

            allowed, reason = self.risk.can_trade(
                self.paper.trade_manager
            )
           
            # -----------------------------------------
            # Open Paper Trade
            # -----------------------------------------

            if (
                signal.signal != "WAIT"
                and allowed
                and not self.paper.trade_manager.is_active()
            ):

                ok, message = False, ""

                if signal.signal == "BUY CE":

                    ok, message = self.paper.buy(
                        symbol=feed.get("instrument", ""),
                        qty=1,
                        entry=signal.entry,
                        stoploss=signal.stoploss,
                        target=signal.target,
                    )

                elif signal.signal == "BUY PE":

                    ok, message = self.paper.sell(
                        symbol=feed.get("instrument", ""),
                        qty=1,
                        entry=signal.entry,
                        stoploss=signal.stoploss,
                        target=signal.target,
                    )

                if ok:

                    self.logger.info(
                        "PAPER TRADE OPENED"
                    )

                    self.logger.info(
                        self.paper.get_trade()
                    )

                else:

                    self.logger.info(message)

            # -----------------------------------------
            # Update Active Trade
            # -----------------------------------------

            trade = self.paper.get_trade()

            if trade.active:

                self.paper.update(
                    self.last_price
                )

                exit_result = self.exit.check(
                    {
                        "side": trade.side,
                        "target": trade.target,
                        "trailing_sl": trade.trailing_sl,
                    },
                    self.last_price,
                )

                if exit_result:

                    pnl = trade.pnl

                    self.paper.square_off()

                    self.risk.record_trade(pnl)

                    self.logger.info(
                        f"TRADE CLOSED : "
                        f"{exit_result['reason']} | "
                        f"PnL={pnl:.2f}"
                    )

        except Exception as e:

            self.logger.exception(
                f"LiveFeed Error : {e}"
            )

    # =====================================================
    # MARKET ENGINE
    # =====================================================
    # MARKET ENGINE
    # =====================================================

    def get_market_engine(self):

        return self.market

    # =====================================================
    # LATEST SIGNAL
    # =====================================================

    def get_latest_signal(self):

        return self.last_signal

    # =====================================================
    # LAST PRICE
    # =====================================================

    def get_last_price(self):

        return self.last_price

    # =====================================================
    # ACTIVE TRADE
    # =====================================================

    def get_active_trade(self):

        trade = self.paper.get_trade()

        if trade.active:
            return trade

        return None

    # =====================================================
    # STATUS
    # =====================================================

    def status(self):

        trade = self.paper.get_trade()

        return {

            "price": self.last_price,

            "signal": self.last_signal,

            "market_ready": self.market.is_ready(),

            "trade_active": trade.active,

            "trade": trade,

            "risk": self.risk.summary()

        }
    # =====================================================
    # RESET
    # =====================================================

    def reset(self):

        self.market.reset()

        self.last_signal = "WAIT"

        self.last_price = 0.0

        self.logger.info(
            "Live Feed Reset"
        )

    # =====================================================
    # READY
    # =====================================================

    def is_ready(self):

        return self.market.is_ready()