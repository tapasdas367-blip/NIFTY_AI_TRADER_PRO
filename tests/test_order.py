from order.order_manager import OrderManager

order = OrderManager()

order.paper_buy(

    instrument="NSE_INDEX|Nifty 50",

    price=24050,

    qty=1

)

order.paper_sell(

    instrument="NSE_INDEX|Nifty 50",

    price=24100,

    qty=1

)