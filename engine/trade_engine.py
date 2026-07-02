from strategy.strategy_engine import StrategyEngine
from risk.risk_manager import RiskManager
from order.order_manager import OrderManager
from engine.position_manager import PositionManager
from engine.exit_manager import ExitManager


class TradeEngine:

    def __init__(self):

        self.strategy = StrategyEngine()
        self.risk = RiskManager()
        self.order = OrderManager()

        self.position = PositionManager()
        self.exit = ExitManager()

    # =====================================================
    # PROCESS NEW CANDLE
    # =====================================================

    def process(self, candle_data):

        signal = self.strategy.generate_signal(candle_data)

        print("\n" + "=" * 60)
        print("STRATEGY RESULT")
        print("=" * 60)
        print(signal)

        # Already in trade
        if self.position.has_position():
            return

        if signal["signal"] == "WAIT":
            return

        trade = self.risk.calculate(
            signal=signal["signal"],
            price=candle_data["CLOSE"]
        )

        print("\n" + "=" * 60)
        print("TRADE SETUP")
        print("=" * 60)
        print(trade)

        qty = 65

        if signal["signal"] == "BUY":

            if self.position.open_position(
                signal="BUY",
                price=trade["Entry"],
                qty=qty
            ):

                self.position.set_levels(
                    stoploss=trade["StopLoss"],
                    target=trade["Target"]
                )

                self.order.paper_buy(
                    instrument="NSE_INDEX|Nifty 50",
                    price=trade["Entry"],
                    qty=qty
                )

        elif signal["signal"] == "SELL":

            if self.position.open_position(
                signal="SELL",
                price=trade["Entry"],
                qty=qty
            ):

                self.position.set_levels(
                    stoploss=trade["StopLoss"],
                    target=trade["Target"]
                )

                self.order.paper_sell(
                    instrument="NSE_INDEX|Nifty 50",
                    price=trade["Entry"],
                    qty=qty
                )

    # =====================================================
    # CHECK LIVE EXIT
    # =====================================================

    def check_exit(self, live_price):

        if not self.position.has_position():
            return

        result = self.exit.check(
            self.position.current(),
            live_price
        )

        if result is None:
            return

        trade = self.position.close_position(
            exit_price=result["price"],
            reason=result["reason"]
        )

        print("\n" + "=" * 60)
        print("TRADE FINISHED")
        print("=" * 60)
        print(trade)