import os
import time
from datetime import datetime, timedelta

from dotenv import load_dotenv

import upstox_client
from upstox_client.rest import ApiException

from engine.logger import get_logger

load_dotenv()


class UpstoxBroker:
    """
    FINAL Production Broker
    Compatible with Upstox SDK 2.28.0
    """

    API_VERSION = "2.0"

    RETRY_COUNT = 3

    RETRY_DELAY = 1

    # =====================================================
    # INIT
    # =====================================================

    def __init__(self):

        self.logger = get_logger()

        token = os.getenv(
            "UPSTOX_ACCESS_TOKEN"
        )

        if not token:

            raise RuntimeError(
                "UPSTOX_ACCESS_TOKEN not found in .env"
            )

        configuration = upstox_client.Configuration()

        configuration.access_token = token

        self.api_client = upstox_client.ApiClient(
            configuration
        )

        # -----------------------------------------
        # APIs
        # -----------------------------------------

        self.market = upstox_client.MarketQuoteApi(
            self.api_client
        )

        self.history = upstox_client.HistoryApi(
            self.api_client
        )

        try:

            self.order = upstox_client.OrderApi(
                self.api_client
            )

        except Exception:

            self.order = None

        try:

            self.portfolio = upstox_client.PortfolioApi(
                self.api_client
            )

        except Exception:

            self.portfolio = None

        self.logger.info(
            "Upstox Broker Initialized"
        )

    # =====================================================
    # RETRY
    # =====================================================

    def _retry(
        self,
        func,
        *args,
        retry=None,
        delay=None,
        **kwargs
    ):

        retry = retry or self.RETRY_COUNT

        delay = delay or self.RETRY_DELAY

        last_error = None

        for attempt in range(retry):

            try:

                return func(
                    *args,
                    **kwargs
                )

            except Exception as e:

                last_error = e

                self.logger.warning(

                    f"Retry {attempt+1}/{retry}: {e}"

                )

                time.sleep(delay)

        raise last_error

    # =====================================================
    # CONNECTION TEST
    # =====================================================

    def test_connection(self):

        try:

            return self.market is not None

        except Exception as e:

            self.logger.exception(e)

            return False

    # =====================================================
    # LIVE LTP
    # =====================================================

    def get_ltp(
        self,
        instrument
    ):

        try:

            response = self._retry(

                self.market.ltp,

                instrument,

                self.API_VERSION

            )

            data = response.to_dict()

            key = instrument.replace(
                "|",
                ":"
            )

            if key not in data.get(
                "data",
                {}
            ):

                return None

            return data["data"][key][
                "last_price"
            ]

        except ApiException as e:

            self.logger.error(
                f"LTP Error : {e}"
            )

            return None

        except Exception as e:

            self.logger.exception(e)

            return None

    # =====================================================
    # FULL QUOTE
    # =====================================================

    def get_quote(
        self,
        instrument
    ):

        try:

            response = self._retry(

                self.market.get_full_market_quote,

                instrument,

                self.API_VERSION

            )

            return response.to_dict()

        except Exception as e:

            self.logger.exception(e)

            return None
    # =====================================================
    # INTRADAY 1 MINUTE DATA
    # =====================================================

    def get_intraday_1min(
        self,
        instrument
    ):

        try:

            response = self._retry(

                self.history.get_intra_day_candle_data,

                instrument,

                "1minute",

                self.API_VERSION

            )

            data = response.to_dict()

            candles = data.get(
                "data",
                {}
            ).get(
                "candles",
                []
            )

            if candles:

                self.logger.info(

                    f"Loaded {len(candles)} intraday candles."

                )

                return data

            self.logger.warning(

                "Intraday candles unavailable. Loading previous trading day."

            )

            return self.get_previous_day_history(
                instrument
            )

        except ApiException as e:

            self.logger.error(

                f"Intraday API Error : {e}"

            )

            return self.get_previous_day_history(
                instrument
            )

        except Exception as e:

            self.logger.exception(e)

            return self.get_previous_day_history(
                instrument
            )

    # =====================================================
    # PREVIOUS TRADING DAY
    # =====================================================

    def get_previous_day_history(
        self,
        instrument
    ):

        previous = datetime.now() - timedelta(days=1)

        while previous.weekday() >= 5:

            previous -= timedelta(days=1)

        return self.get_history(

            instrument,

            previous.strftime("%Y-%m-%d")

        )

    # =====================================================
    # HISTORICAL DATA
    # =====================================================

    def get_history(
        self,
        instrument,
        date
    ):

        try:

            response = self._retry(

                self.history.get_historical_candle_data,

                instrument,

                "1minute",

                date,

                self.API_VERSION

            )

            data = response.to_dict()

            candles = data.get(
                "data",
                {}
            ).get(
                "candles",
                []
            )

            self.logger.info(

                f"Historical candles : {len(candles)}"

            )

            return data

        except ApiException as e:

            self.logger.error(

                f"History API Error : {e}"

            )

            return {

                "status": "error",

                "data": {

                    "candles": []

                }

            }

        except Exception as e:

            self.logger.exception(e)

            return {

                "status": "error",

                "data": {

                    "candles": []

                }

            }

    # =====================================================
    # LAST CANDLE
    # =====================================================

    def get_last_candle(
        self,
        instrument
    ):

        history = self.get_intraday_1min(
            instrument
        )

        candles = history.get(
            "data",
            {}
        ).get(
            "candles",
            []
        )

        if not candles:

            return None

        return candles[0]

    # =====================================================
    # LAST PRICE FROM HISTORY
    # =====================================================

    def get_last_close(
        self,
        instrument
    ):

        candle = self.get_last_candle(
            instrument
        )

        if candle is None:

            return None

        try:

            return float(candle[4])

        except Exception:

            return None
    # =====================================================
    # PLACE ORDER
    # =====================================================

    def place_order(
        self,
        request
    ):

        if self.order is None:

            self.logger.error(
                "Order API not available."
            )

            return None

        try:

            response = self._retry(

                self.order.place_order,

                body=request,

                api_version=self.API_VERSION

            )

            self.logger.info(
                "Order Placed Successfully"
            )

            return response.to_dict()

        except ApiException as e:

            self.logger.error(
                f"Place Order API Error : {e}"
            )

            return None

        except Exception as e:

            self.logger.exception(e)

            return None

    # =====================================================
    # MODIFY ORDER
    # =====================================================

    def modify_order(
        self,
        request
    ):

        if self.order is None:

            return None

        try:

            response = self._retry(

                self.order.modify_order,

                body=request,

                api_version=self.API_VERSION

            )

            self.logger.info(
                "Order Modified"
            )

            return response.to_dict()

        except ApiException as e:

            self.logger.error(
                f"Modify Order Error : {e}"
            )

            return None

        except Exception as e:

            self.logger.exception(e)

            return None

    # =====================================================
    # CANCEL ORDER
    # =====================================================

    def cancel_order(
        self,
        order_id
    ):

        if self.order is None:

            return None

        try:

            response = self._retry(

                self.order.cancel_order,

                order_id=order_id,

                api_version=self.API_VERSION

            )

            self.logger.info(
                f"Order Cancelled : {order_id}"
            )

            return response.to_dict()

        except ApiException as e:

            self.logger.error(
                f"Cancel Order Error : {e}"
            )

            return None

        except Exception as e:

            self.logger.exception(e)

            return None

    # =====================================================
    # ORDER DETAILS
    # =====================================================

    def get_order_details(
        self,
        order_id
    ):

        if self.order is None:

            return None

        try:

            response = self._retry(

                self.order.get_order_details,

                order_id=order_id,

                api_version=self.API_VERSION

            )

            return response.to_dict()

        except Exception as e:

            self.logger.exception(e)

            return None

    # =====================================================
    # ORDER BOOK
    # =====================================================

    def get_order_book(self):

        if self.order is None:

            return []

        try:

            response = self._retry(

                self.order.get_order_book,

                api_version=self.API_VERSION

            )

            data = response.to_dict()

            return data.get(
                "data",
                []
            )

        except Exception as e:

            self.logger.exception(e)

            return []

    # =====================================================
    # ORDER STATUS
    # =====================================================

    def get_order_status(
        self,
        order_id
    ):

        order = self.get_order_details(
            order_id
        )

        if not order:

            return None

        return order.get(
            "data",
            {}
        ).get(
            "status"
        )
    # =====================================================
    # POSITIONS
    # =====================================================

    def get_positions(self):

        if self.portfolio is None:

            return []

        try:

            response = self._retry(

                self.portfolio.get_positions

            )

            data = response.to_dict()

            return data.get(
                "data",
                []
            )

        except ApiException as e:

            self.logger.error(
                f"Positions API Error : {e}"
            )

            return []

        except Exception as e:

            self.logger.exception(e)

            return []

    # =====================================================
    # HOLDINGS
    # =====================================================

    def get_holdings(self):

        if self.portfolio is None:

            return []

        try:

            response = self._retry(

                self.portfolio.get_holdings

            )

            data = response.to_dict()

            return data.get(
                "data",
                []
            )

        except ApiException as e:

            self.logger.error(
                f"Holdings API Error : {e}"
            )

            return []

        except Exception as e:

            self.logger.exception(e)

            return []

    # =====================================================
    # FUNDS / MARGIN
    # =====================================================

    def get_funds(self):

        if self.portfolio is None:

            return None

        try:

            response = self._retry(

                self.portfolio.get_user_fund_margin,

                self.API_VERSION

            )

            return response.to_dict()

        except ApiException as e:

            self.logger.error(
                f"Funds API Error : {e}"
            )

            return None

        except Exception as e:

            self.logger.exception(e)

            return None

    # =====================================================
    # AVAILABLE BALANCE
    # =====================================================

    def get_available_balance(self):

        funds = self.get_funds()

        if not funds:

            return 0.0

        try:

            equity = funds.get(
                "data",
                {}
            ).get(
                "equity",
                {}
            )

            return float(

                equity.get(
                    "available_margin",
                    0
                )

            )

        except Exception:

            return 0.0

    # =====================================================
    # POSITION EXISTS
    # =====================================================

    def has_open_position(self):

        positions = self.get_positions()

        for position in positions:

            try:

                qty = float(

                    position.get(
                        "quantity",
                        0
                    )

                )

                if qty != 0:

                    return True

            except Exception:

                continue

        return False

    # =====================================================
    # PORTFOLIO SUMMARY
    # =====================================================

    def portfolio_summary(self):

        return {

            "positions": len(

                self.get_positions()

            ),

            "holdings": len(

                self.get_holdings()

            ),

            "available_balance": self.get_available_balance()

        }
    # =====================================================
    # MARKET STATUS
    # =====================================================

    def is_market_open(self):

        now = datetime.now()

        if now.weekday() >= 5:
            return False

        current = now.strftime("%H:%M")

        return "09:15" <= current <= "15:30"

    # =====================================================
    # WAIT FOR MARKET
    # =====================================================

    def wait_until_market_open(self):

        self.logger.info(
            "Waiting for market open..."
        )

        while not self.is_market_open():

            time.sleep(30)

        self.logger.info(
            "Market Open"
        )

    # =====================================================
    # SERVER TIME
    # =====================================================

    def server_time(self):

        return datetime.now()

    # =====================================================
    # HEALTH
    # =====================================================

    def health(self):

        return {

            "connected": self.test_connection(),

            "market_open": self.is_market_open(),

            "api_version": self.API_VERSION,

            "order_api": self.order is not None,

            "portfolio_api": self.portfolio is not None

        }

    # =====================================================
    # LOGOUT / CLEANUP
    # =====================================================

    def close(self):

        try:

            if self.api_client:

                del self.api_client

        except Exception:

            pass

        self.logger.info(
            "Broker Closed"
        )

    # =====================================================
    # INFORMATION
    # =====================================================

    def info(self):

        return {

            "broker": "UPSTOX",

            "sdk": "2.28.0",

            "api_version": self.API_VERSION,

            "supports_live_orders": self.order is not None,

            "supports_portfolio": self.portfolio is not None

        }

    # =====================================================
    # STRING
    # =====================================================

    def __str__(self):

        return (

            f"UpstoxBroker(API={self.API_VERSION})"

        )

    # =====================================================
    # REPRESENTATION
    # =====================================================

    def __repr__(self):

        return self.__str__()