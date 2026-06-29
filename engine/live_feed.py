from engine.market_engine import MarketEngine


class LiveFeed:

    def __init__(self):

        self.market = MarketEngine()

    def on_price(self, price, volume=0):

        try:

            self.market.on_tick(
                price=float(price),
                volume=int(volume)
            )

        except Exception as e:

            print("LiveFeed Error:", e)

    def get_market_engine(self):

        return self.market