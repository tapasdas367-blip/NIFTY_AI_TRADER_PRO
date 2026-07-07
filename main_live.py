import time
import logging

from broker.live_feed import LiveFeed
from indicator.indicator_engine import IndicatorEngine
from strategy.strategy_engine import StrategyEngine
from risk.risk_manager import RiskManager
from order.order_manager import OrderManager
from trade.trade_manager import TradeManager
from logger.trade_logger import TradeLogger


# =====================================================
# MAIN TRADER
# =====================================================

class NiftyAITrader:

    def __init__(self):

        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s | %(levelname)s | %(message)s"
        )

        self.logger = logging.getLogger("NIFTY_AI")

        self.logger.info("=" * 60)
        self.logger.info("NIFTY AI TRADER PRO v2.1")
        self.logger.info("=" * 60)

        # -------------------------------------------------
        # ENGINES
        # -------------------------------------------------

        self.feed = LiveFeed()

        self.indicator = IndicatorEngine()

        self.strategy = StrategyEngine()

        self.risk = RiskManager()

        self.order_manager = OrderManager()

        self.trade_manager = TradeManager()

        self.trade_logger = TradeLogger()

        # -------------------------------------------------
        # RUNTIME
        # -------------------------------------------------

        self.running = True

        self.last_price = 0.0

        self.candle_loaded = False

    # =====================================================
    # LOAD HISTORICAL DATA
    # =====================================================

    def load_history(self):

        self.logger.info("Loading historical candles...")

        candles = self.feed.load_historical_data()

        if not candles:

            self.logger.warning(
                "No historical candles received."
            )

            return

        for candle in candles:

            self.indicator.add_candle(candle)

        self.logger.info(
            "Historical candles loaded: %d",
            self.indicator.candle_count()
        )

        self.candle_loaded = True

    # =====================================================
    # CONNECT
    # =====================================================

    def connect(self):

        self.logger.info("Connecting broker...")

        self.feed.connect()

        if self.feed.wait_until_connected():

            self.logger.info("Broker connected.")

        else:

            self.logger.warning(
                "WebSocket connection timeout."
            )
    # =====================================================
    # START
    # =====================================================

    def start(self):

        self.connect()

        self.load_history()

        self.logger.info("Main loop started.")

        while self.running:

            try:

                # -----------------------------------------
                # Latest Market Price
                # -----------------------------------------

                price = self.feed.get_ltp()

                if price is not None:

                    self.last_price = price

                # -----------------------------------------
                # Check New Candle
                # -----------------------------------------

                candle = self.feed.get_latest_candle()

                if candle is not None:

                    self.logger.info(
                        "New Candle : %s",
                        candle["time"]
                    )

                    self.indicator.add_candle(candle)

                # -----------------------------------------
                # Indicator Calculation
                # -----------------------------------------

                values = self.indicator.calculate()

                if values is None:

                    time.sleep(1)

                    continue

                # -----------------------------------------
                # Strategy
                # -----------------------------------------

                signal = self.strategy.generate(values)

                self.logger.info(
                    "\n"
                    "================ LIVE STATUS ================\n"
                    f"PRICE      : {self.last_price}\n"
                    f"SIGNAL     : {signal}\n"
                    f"BUY SCORE  : {values['BUY_SCORE']}\n"
                    f"SELL SCORE : {values['SELL_SCORE']}\n"
                    f"AI SCORE   : {values['AI_SCORE']}\n"
                    f"TREND      : {values['TREND']}\n"
                    f"RSI        : {values['RSI']:.2f}\n"
                    f"ADX        : {values['ADX']:.2f}\n"
                    f"EMA20      : {values['EMA20']:.2f}\n"
                    f"EMA50      : {values['EMA50']:.2f}\n"
                    f"EMA200     : {values['EMA200']:.2f}\n"
                    f"ATR        : {values['ATR']:.2f}\n"
                    "============================================"
                )

                # -----------------------------------------
                # Risk Calculation
                # -----------------------------------------

                risk = self.risk.calculate(
                    signal,
                    values
                )
                # -----------------------------------------
                # OPEN NEW PAPER TRADE
                # -----------------------------------------

                if (
                    risk is not None
                    and self.trade_manager.get_active_trade() is None
                ):

                    order = self.order_manager.place_order(
                        signal,
                        risk
                    )

                    if order:

                        self.trade_manager.open_trade(order)

                        self.logger.info("")

                        self.logger.info("=" * 60)

                        self.logger.info("PAPER TRADE OPENED")

                        self.logger.info(order)

                        self.logger.info("=" * 60)

                # -----------------------------------------
                # UPDATE ACTIVE TRADE
                # -----------------------------------------

                closed_trade = self.trade_manager.update(
                    self.last_price
                )

                # -----------------------------------------
                # TRADE CLOSED
                # -----------------------------------------

                if closed_trade:

                    self.trade_logger.log_trade(
                        closed_trade
                    )

                    self.logger.info("")

                    self.logger.info("=" * 60)

                    self.logger.info("TRADE CLOSED")

                    self.logger.info(closed_trade)

                    self.logger.info("=" * 60)

                time.sleep(1)

            except KeyboardInterrupt:

                self.logger.info(
                    "Keyboard interrupt received."
                )

                self.stop()

                break

            except Exception as e:

                self.logger.exception(
                    "Runtime Error: %s",
                    e
                )

                time.sleep(2)
    # =====================================================
    # STOP
    # =====================================================

    def stop(self):

        self.logger.info("Stopping NIFTY AI Trader...")

        self.running = False

        try:

            self.feed.disconnect()

        except Exception as e:

            self.logger.warning(
                "Feed disconnect failed: %s",
                e
            )

        self.logger.info("=" * 60)
        self.logger.info("SYSTEM STOPPED")
        self.logger.info("=" * 60)


# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":

    trader = NiftyAITrader()

    try:

        trader.start()

    except KeyboardInterrupt:

        trader.stop()

    except Exception as e:

        logging.exception("Fatal Error: %s", e)