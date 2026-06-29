from data.market_buffer import MarketBuffer
from datetime import datetime

buffer = MarketBuffer()

for i in range(5):

    buffer.add_candle({

        "time": datetime.now(),

        "open": 24000+i,

        "high": 24010+i,

        "low":23990+i,

        "close":24005+i,

        "volume":100

    })

print(buffer.get_dataframe())