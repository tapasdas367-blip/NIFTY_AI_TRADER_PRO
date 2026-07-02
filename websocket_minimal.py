import os
import time
from dotenv import load_dotenv
import upstox_client

load_dotenv()

configuration = upstox_client.Configuration()
configuration.access_token = os.getenv("UPSTOX_ACCESS_TOKEN")

api_client = upstox_client.ApiClient(configuration)


def on_open():
    print("OPEN EVENT")


def on_close():
    print("CLOSE EVENT")


def on_error(err):
    print("ERROR EVENT")
    print(err)


def on_message(msg):
    print("MESSAGE RECEIVED")
    print(type(msg))
    print(msg)


streamer = upstox_client.MarketDataStreamerV3(
    api_client,
    ["NSE_INDEX|Nifty 50"],
    "full"
)

streamer.on("open", on_open)
streamer.on("close", on_close)
streamer.on("error", on_error)
streamer.on("message", on_message)

print("Connecting...")

streamer.connect()

while True:
    time.sleep(1)