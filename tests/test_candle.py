import time

from data.candle_builder import CandleBuilder

builder = CandleBuilder()

prices = [
    24001,
    24003,
    24005,
    23999,
    24010,
    24008,
]

for p in prices:

    candle = builder.add_tick(p)

    if candle:

        print(candle)

    time.sleep(1)

print(builder.current)