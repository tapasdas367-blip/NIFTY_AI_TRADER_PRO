import datetime


class OrderManager:

    def __init__(self):

        self.paper_trade = True

        self.orders = []

    def place_order(self, signal, risk):

        if signal == "WAIT":
            return None

        order = {

            "time": datetime.datetime.now(),

            "side": signal,

            "entry": risk["ENTRY"],

            "sl": risk["SL"],

            "target": risk["TARGET"],

            "status": "OPEN"

        }

        self.orders.append(order)

        print()

        print("=" * 60)

        print("ORDER CREATED")

        print(order)

        print("=" * 60)

        print()

        return order

    def open_orders(self):

        return self.orders

    def close_order(self, order, exit_price):

        order["status"] = "CLOSED"

        order["exit"] = exit_price

        return order