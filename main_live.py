import signal
import sys
import time

from broker.upstox_client import UpstoxBroker
from broker.websocket_v3 import UpstoxWebSocketV3
from engine.live_feed import LiveFeed
from engine.logger import get_logger


class NiftyAITrader:

    def __init__(self):

        self.logger = get_logger()

        self.logger.info("=" * 60)
        self.logger.info("NIFTY AI TRADER PRO")
        self.logger.info("=" * 60)

        self.feed = LiveFeed()

        self.broker = UpstoxBroker()

        self.ws = None

        self.running = False
    # =====================================================
    # CONNECT WEBSOCKET
    # =====================================================

    def connect(self):

        self.logger.info("Connecting to Upstox WebSocket...")

        self.ws = UpstoxWebSocketV3(
            on_tick=self.feed.on_price
        )

        self.ws.connect()

        self.running = True

        self.logger.info("WebSocket Connected")

    # =====================================================
    # DISCONNECT
    # =====================================================

    def disconnect(self):

        self.running = False

        if self.ws:

            try:

                self.ws.stop()

            except Exception as e:

                self.logger.warning(
                    f"Disconnect Error : {e}"
                )

        self.logger.info("WebSocket Disconnected")
    # =====================================================
    # MAIN LOOP
    # =====================================================

    def start(self):

        self.connect()

        self.logger.info("NIFTY AI TRADER Started")

        while self.running:

            try:

                status = self.feed.status()

                self.logger.info(

                    f"PRICE={status['price']:.2f} | "

                    f"SIGNAL={status['signal']} | "

                    f"TRADE={'YES' if status['trade_active'] else 'NO'}"

                )

                time.sleep(1)

            except KeyboardInterrupt:

                self.stop()

                break

            except Exception as e:

                self.logger.exception(
                    f"Runtime Error : {e}"
                )

                time.sleep(2)

    # =====================================================
    # STOP
    # =====================================================

    def stop(self):

        self.logger.info("Stopping Trader...")

        self.disconnect()

        self.logger.info("Trader Stopped")
# =====================================================
# SIGNAL HANDLER
# =====================================================

def signal_handler(sig, frame):

    print("\n")

    print("=" * 60)

    print("Stopping NIFTY AI TRADER PRO...")

    print("=" * 60)

    global trader

    if trader is not None:

        trader.stop()

    sys.exit(0)


# =====================================================
# MAIN
# =====================================================

trader = None


def main():

    global trader

    signal.signal(
        signal.SIGINT,
        signal_handler
    )

    signal.signal(
        signal.SIGTERM,
        signal_handler
    )

    trader = NiftyAITrader()

    trader.start()
# =====================================================
# ENTRY POINT
# =====================================================

if __name__ == "__main__":

    try:

        main()

    except KeyboardInterrupt:

        print("\nKeyboard Interrupt")

        if trader is not None:

            trader.stop()

    except Exception as e:

        import traceback

        traceback.print_exc()

        if trader is not None:

            try:

                trader.stop()

            except Exception:

                pass

        sys.exit(1)