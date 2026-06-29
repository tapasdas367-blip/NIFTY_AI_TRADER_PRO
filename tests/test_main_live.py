from main_live import on_tick

ticks = [
    {"price":24000,"volume":100},
    {"price":24005,"volume":120},
    {"price":24010,"volume":130},
    {"price":24020,"volume":150},
    {"price":24025,"volume":160},
    {"price":24030,"volume":180},
    {"price":24035,"volume":200},
]

for tick in ticks:
    on_tick(tick)