from data.tick_buffer import TickBuffer

buffer = TickBuffer()

buffer.add_tick({
    "price": 24000,
    "volume": 100
})

buffer.add_tick({
    "price": 24005,
    "volume": 150
})

buffer.add_tick({
    "price": 24010,
    "volume": 200
})

print("Buffer Size :", buffer.size())

print("\nLatest Tick:")
print(buffer.get_latest_tick())

print("\nAll Ticks:")
print(buffer.get_all_ticks())