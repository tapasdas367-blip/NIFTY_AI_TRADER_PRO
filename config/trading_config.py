"""
NIFTY AI TRADER PRO
Global Trading Configuration
"""

class TradingConfig:

    # ==================================================
    # BROKER
    # ==================================================

    BROKER = "UPSTOX"

    INSTRUMENT = "NSE_INDEX|Nifty 50"

    # Current NIFTY lot size
    LOT_SIZE = 65

    PAPER_TRADING = True

    LIVE_TRADING = False

    # ==================================================
    # MARKET SESSION
    # ==================================================

    MARKET_OPEN = "09:15"

    NO_NEW_ENTRY = "15:15"

    MARKET_CLOSE = "15:30"

    # ==================================================
    # INDICATORS
    # ==================================================

    EMA_FAST = 6

    EMA_SHORT = 20

    EMA_MEDIUM = 50

    EMA_LONG = 200

    RSI_PERIOD = 14

    ATR_PERIOD = 14

    ADX_PERIOD = 14

    VOLUME_EMA = 20

    # ==================================================
    # AI ENGINE
    # ==================================================

    BUY_SCORE = 80

    SELL_SCORE = 80

    MIN_CONFIDENCE = 30

    ADX_TREND = 25
    # ==================================================
    # MACD
    # ==================================================

    MACD_FAST = 12

    MACD_SLOW = 26

    MACD_SIGNAL = 9

    # ==================================================
    # STRATEGY FILTERS
    # ==================================================

    USE_EMA_FILTER = True

    USE_MACD_FILTER = True

    USE_RSI_FILTER = True

    USE_VWAP_FILTER = True

    USE_SUPERTREND_FILTER = True

    USE_HEIKEN_FILTER = True

    REQUIRE_ALL_FILTERS = False

    RSI_BUY = 55

    RSI_SELL = 45

    # ==================================================
    # RISK
    # ==================================================

    RISK_PER_TRADE = 1.0

    MAX_TRADES_PER_DAY = 5

    MAX_CONSECUTIVE_LOSS = 3

    DAILY_MAX_LOSS = 5000

    DAILY_TARGET = 10000

    COOLDOWN_CANDLES = 5

    # ==================================================
    # POSITION
    # ==================================================

    DEFAULT_SL_POINTS = 20

    DEFAULT_TARGET_POINTS = 40

    TRAILING_SL = True

    BREAK_EVEN = True

    PARTIAL_BOOKING = True

    # ==================================================
    # LOGGING
    # ==================================================

    SAVE_LOG = True

    SAVE_TRADES = True

    PRINT_AI_STATUS = True

    # ==================================================
    # SYSTEM
    # ==================================================

    REFRESH_RATE = 1

    AUTO_RECONNECT = True

    DEBUG = False