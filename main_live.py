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

        # -----------------------------
        # Logger
        # -----------------------------

        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s | %(levelname)s | %(message)s"
        )

        self.logger = logging.getLogger("NIFTY_AI")

        # -----------------------------
        # Engines
        # -----------------------------

        self.feed = LiveFeed()

        self.indicator = IndicatorEngine()

        self.strategy = StrategyEngine()

        self.risk = RiskManager()

        self.order_manager = OrderManager()

        self.trade_manager = TradeManager()

        self.trade_logger = TradeLogger()

        # -----------------------------
        # Runtime
        # -----------------------------

        self.running = True

        self.last_price = 0

        self.active_trade = None
    # =====================================================
    # START
    # =====================================================

    def start(self):

        self.logger.info("NIFTY AI TRADER STARTED")

        self.logger.info("Connecting broker...")

        self.feed.connect()

        self.logger.info("System running")

        # ----------------------------------------
        # Load historical candles
        # ----------------------------------------

        self.logger.info("Loading historical candles...")

        candles = self.feed.load_historical_data()

        if candles is not None:

            for candle in candles:

                self.indicator.add_candle(candle)

            self.logger.info(
                f"Loaded {self.indicator.candle_count()} candles."
            )

        self.logger.info("Main loop started")

        while self.running:

            try:

                # ---------------------------------
                # GET LIVE PRICE
                # ---------------------------------

                self.last_price = self.feed.get_ltp()

                # ---------------------------------
                # CHECK NEW CANDLE
                # ---------------------------------

                candle = self.feed.get_latest_candle()

                if candle is not None:

                    self.logger.info(
                        f"Candle formed: {candle}"
                    )

                    self.indicator.add_candle(candle)

                # ---------------------------------
                # CALCULATE INDICATORS
                # ---------------------------------

                values = self.indicator.calculate()

                if values is None:

                    self.logger.info(
                        f"Waiting... Candles={self.indicator.candle_count()}"
                    )

                    time.sleep(1)

                    continue

                # ---------------------------------
                # STRATEGY
                # ---------------------------------

                signal = self.strategy.generate(values)
                # ---------------------------------
                # LIVE STATUS
                # ---------------------------------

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

                # ---------------------------------
                # RISK MANAGEMENT
                # ---------------------------------

                risk = self.risk.calculate(
                    signal,
                    values
                )

                # ---------------------------------
                # CREATE NEW PAPER TRADE
                # ---------------------------------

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

                # ---------------------------------
                # UPDATE ACTIVE TRADE
                # ---------------------------------

                closed_trade = self.trade_manager.update(
                    self.last_price
                )
                # ---------------------------------
                # TRADE CLOSED
                # ---------------------------------

                if closed_trade:

                    self.trade_logger.log_trade(closed_trade)

                    self.logger.info("")

                    self.logger.info("=" * 60)

                    self.logger.info("TRADE CLOSED")

                    self.logger.info(closed_trade)

                    self.logger.info("=" * 60)

                time.sleep(1)

            except Exception as e:

                self.logger.error(
                    f"Runtime error: {e}"
                )

                time.sleep(2)

    # =====================================================
    # STOP
    # =====================================================

    def stop(self):

        self.running = False

        self.logger.info(
            "SYSTEM STOPPED"
        )


# =====================================================
# MAIN
# =====================================================

if __name__ == "__main__":

    trader = NiftyAITrader()

    try:

        trader.start()

    except KeyboardInterrupt:

        trader.stop()