from indicators.ema import ema
from indicators.rsi import rsi
from indicators.heiken_ashi import heiken_ashi


def generate_signal(close_prices, ohlc_df):

    ema6 = ema(close_prices)

    rsi14 = rsi(close_prices)

    ha = heiken_ashi(ohlc_df)

    last_close = close_prices[-1]

    last_ha_open = ha["HA_Open"].iloc[-1]
    last_ha_close = ha["HA_Close"].iloc[-1]

    signal = "WAIT"
    confidence = 50

    if (
        ema6 is not None
        and rsi14 is not None
    ):

        # BUY CE

        if (
            last_close > ema6
            and last_ha_close > last_ha_open
            and rsi14 > 55
        ):

            signal = "BUY CE"
            confidence = 85

        # BUY PE

        elif (
            last_close < ema6
            and last_ha_close < last_ha_open
            and rsi14 < 45
        ):

            signal = "BUY PE"
            confidence = 85

    entry = last_close

    stoploss = round(entry * 0.998, 2)

    target = round(entry * 1.004, 2)

    return {
        "signal": signal,
        "ema": round(ema6, 2) if ema6 else None,
        "rsi": round(rsi14, 2) if rsi14 else None,
        "entry": entry,
        "sl": stoploss,
        "target": target,
        "confidence": confidence
    }