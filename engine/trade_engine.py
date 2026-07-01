from strategy.strategy_engine import StrategyEngine
from risk.risk_manager import RiskManager
from order.order_manager import OrderManager


class TradeEngine:

    def __init__(self):

        self.strategy = StrategyEngine()
        self.risk = RiskManager()
        self.order = OrderManager()

    def process(self, candle_data):

        signal = self.strategy.generate_signal(candle_data)

        print("\nStrategy Result")
        print(signal)

        if signal["signal"] == "WAIT":

            print("\nNo Trade Signal")
            return

        trade = self.risk.calculate(
            signal=signal["signal"],
            price=candle_data["CLOSE"]
        )

        print("\nTrade Setup")
        print(trade)

        if signal["signal"] == "BUY":

            self.order.paper_buy(
                instrument="NSE_INDEX|Nifty 50",
                price=trade["Entry"],
                qty=65
            )

        elif signal["signal"] == "SELL":

            self.order.paper_sell(
                instrument="NSE_INDEX|Nifty 50",
                price=trade["Entry"],
                qty=65
            )