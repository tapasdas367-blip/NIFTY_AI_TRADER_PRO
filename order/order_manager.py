import os

import upstox_client

from dotenv import load_dotenv

load_dotenv()


class OrderManager:

    def __init__(self):

        self.api_key = os.getenv("UPSTOX_API_KEY")
        self.api_secret = os.getenv("UPSTOX_API_SECRET")
        self.access_token = os.getenv("UPSTOX_ACCESS_TOKEN")

        if not self.access_token:
            raise Exception("UPSTOX_ACCESS_TOKEN not found in .env")

        configuration = upstox_client.Configuration()
        configuration.access_token = self.access_token

        self.client = upstox_client.OrderApi(
            upstox_client.ApiClient(configuration)
        )

        print("\nUpstox Connected Successfully")

    def paper_buy(self, instrument, price, qty):

        print("\n" + "=" * 40)
        print("PAPER BUY ORDER")
        print("=" * 40)
        print("Instrument :", instrument)
        print("Price      :", price)
        print("Quantity   :", qty)
        print("=" * 40)

        return True

    def paper_sell(self, instrument, price, qty):

        print("\n" + "=" * 40)
        print("PAPER SELL ORDER")
        print("=" * 40)
        print("Instrument :", instrument)
        print("Price      :", price)
        print("Quantity   :", qty)
        print("=" * 40)

        return True