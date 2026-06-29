import time

from data.candle_builder import CandleBuilder

builder = CandleBuilder()

prices = [
    24000,
    24005,
    23998,
    24010,
    24008
]

for p in prices:

    builder.update(
        price=p,
        volume=100
    )

    print(builder.get_current_candle())

    time.sleep(1)