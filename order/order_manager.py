import os
from dotenv import load_dotenv

load_dotenv()

try:
    import upstox_client
    SDK_AVAILABLE = True
except Exception:
    SDK_AVAILABLE = False


class OrderManager:

    def __init__(self):

        self.paper_mode = True

        self.access_token = os.getenv("UPSTOX_ACCESS_TOKEN")

        if SDK_AVAILABLE and self.access_token:

            try:

                configuration = upstox_client.Configuration()
                configuration.access_token = self.access_token

                self.client = upstox_client.OrderApi(
                    upstox_client.ApiClient(configuration)
                )

                print("\nUpstox Order API Ready")

            except Exception as e:

                print("\nOrder API Initialization Failed")
                print(e)

                self.client = None

        else:

            self.client = None

            print("\nRunning in Paper Trading Mode")

    # ===========================================
    # PAPER BUY
    # ===========================================

    def paper_buy(self, instrument, price, qty):

        print("\n" + "=" * 60)
        print("PAPER BUY")
        print("=" * 60)

        print(f"Instrument : {instrument}")
        print(f"Entry      : {price}")
        print(f"Quantity   : {qty}")

        return True

    # ===========================================
    # PAPER SELL
    # ===========================================

    def paper_sell(self, instrument, price, qty):

        print("\n" + "=" * 60)
        print("PAPER SELL")
        print("=" * 60)

        print(f"Instrument : {instrument}")
        print(f"Entry      : {price}")
        print(f"Quantity   : {qty}")

        return True