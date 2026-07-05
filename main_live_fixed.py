# ==============================
# NIFTY AI TRADER PRO V4 - CLEAN FINAL BUILD
# ==============================

import time
from datetime import datetime

import numpy as np
import pandas as pd

from utils.logger import Logger
from broker.api import BrokerAPI
from market.feed import MarketFeed
from indicators.engine import IndicatorEngine
from strategy.signal import StrategyEngine
from risk.manager import RiskManager


class NiftyAITrader:

    def __init__(self):
        self.logger = Logger()

        self.broker = BrokerAPI()
        self.market = MarketFeed()
        self.indicator = IndicatorEngine()
        self.strategy = StrategyEngine()
        self.risk = RiskManager()

        self.running = True
        self.last_price = None
        self.trade = None

        self.logger.log("System initialized")

    def start(self):
        try:
            self.logger.log("Starting system...")

            self.broker.connect()
            self.market.connect()

            self.logger.log("System started successfully")

            self.run()

        except Exception as e:
            self.logger.log(f"Startup error: {e}")
            self.running = False

    def run(self):
        self.logger.log("Trading loop started")

        while self.running:
            try:
                feed = self.market.get_feed()
                self.process_tick(feed)
                time.sleep(1)

            except Exception as e:
                self.logger.log(f"Runtime error: {e}")
                time.sleep(2)

    def process_tick(self, feed):

        if feed is None:
            return

        market = self.market.on_tick(feed)

        if market is None:
            return

        self.last_price = market["close"]

        self.indicator.add_candle(market)

        values = self.indicator.calculate()

        if values is None:
            return

        self.print_dashboard(values)

        signal = self.strategy.generate_signal(values)

        if signal is None:
            return

        print()
        print("=" * 80)
        print("AI SIGNAL")
        print("=" * 80)
        print(f"Signal      : {signal['signal']}")
        print(f"Confidence  : {signal['confidence']}%")
        print(f"Score       : {signal['score']}")
        print(f"Trend       : {signal['trend']}")
        print(f"Reason      : {', '.join(signal['reason'])}")
        print("=" * 80)

    def print_dashboard(self, values):

        print("\n" + "=" * 80)
        print("NIFTY AI TRADER PRO V4 DASHBOARD")
        print("=" * 80)

        print(f"Last Price : {self.last_price}")
        print(f"EMA Fast   : {values.get('ema_fast')}")
        print(f"EMA Slow   : {values.get('ema_slow')}")
        print(f"RSI        : {values.get('rsi')}")
        print(f"ATR        : {values.get('atr')}")
        print(f"VWAP       : {values.get('vwap')}")
        print(f"Trend      : {values.get('trend')}")

        print("=" * 80)


if __name__ == "__main__":
    trader = NiftyAITrader()

    try:
        trader.start()

    except KeyboardInterrupt:
        print("Stopping...")
        trader.running = False

    except Exception as e:
        print(f"Fatal error: {e}")
        trader.running = False