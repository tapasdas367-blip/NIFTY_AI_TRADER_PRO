import datetime


class OrderManager:

    def __init__(self):

        self.paper_trade = True
        self.orders = []

    # ==================================================
    # PLACE ORDER
    # ==================================================

    def place_order(self, signal, risk):

        if signal == "WAIT":
            return None

        if risk is None:
            return None

        order = {

            "time": datetime.datetime.now(),

            "side": signal,

            "entry": risk["ENTRY"],

            "sl": risk["SL"],

            "target": risk["TARGET"],

            # Required by TradeManager
            "atr": risk.get("ATR", 0),

            # Optional (future compatibility)
            "quantity": risk.get("QUANTITY", 1),

            "risk_points": risk.get("RISK_POINTS", 0),

            "reward_points": risk.get("REWARD_POINTS", 0),

            "risk_reward": risk.get("RR", 0),

            "status": "OPEN"
        }

        self.orders.append(order)

        print()
        print("=" * 60)
        print("ORDER CREATED")
        print(f"Time      : {order['time']}")
        print(f"Side      : {order['side']}")
        print(f"Entry     : {order['entry']}")
        print(f"SL        : {order['sl']}")
        print(f"Target    : {order['target']}")
        print(f"ATR       : {order['atr']}")
        print("=" * 60)
        print()

        return order

    # ==================================================
    # OPEN ORDERS
    # ==================================================

    def open_orders(self):

        return [
            order
            for order in self.orders
            if order["status"] == "OPEN"
        ]

    # ==================================================
    # ALL ORDERS
    # ==================================================

    def all_orders(self):

        return self.orders

    # ==================================================
    # CLOSE ORDER
    # ==================================================

    def close_order(self, order, exit_price):

        order["status"] = "CLOSED"

        order["exit"] = round(exit_price, 2)

        if order["side"] == "BUY":
            pnl = exit_price - order["entry"]
        else:
            pnl = order["entry"] - exit_price

        order["pnl"] = round(pnl, 2)

        order["close_time"] = datetime.datetime.now()

        return order

    # ==================================================
    # RESET
    # ==================================================

    def reset(self):

        self.orders = []