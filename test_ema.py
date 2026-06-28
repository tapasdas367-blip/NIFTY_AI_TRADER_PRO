from indicators.ema import ema

prices = [
    23990,
    24005,
    24010,
    24025,
    24020,
    24030,
    24040,
    24055,
    24060,
    24056
]

print("EMA(6) =", ema(prices))