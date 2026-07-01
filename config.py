import os
from dotenv import load_dotenv

load_dotenv()

# ==========================================
# UPSTOX CONFIG
# ==========================================

UPSTOX_ACCESS_TOKEN = os.getenv("UPSTOX_ACCESS_TOKEN")
UPSTOX_API_KEY = os.getenv("UPSTOX_API_KEY")

# ==========================================
# MARKET CONFIG
# ==========================================

INSTRUMENT = "NSE_INDEX|Nifty 50"

# Test with 1 minute
# Change to 15 for live trading

TIMEFRAME = 1

# ==========================================
# TRADING CONFIG
# ==========================================

LOT_SIZE = 65

PAPER_TRADING = True

AUTO_TRADING = False

# ==========================================
# STRATEGY
# ==========================================

EMA_FAST = 6
EMA_MID = 20
EMA_SLOW = 50

# ==========================================
# RISK MANAGEMENT
# ==========================================

DEFAULT_SL_POINTS = 30

DEFAULT_TARGET_POINTS = 60

MAX_TRADES_PER_DAY = 5

# ==========================================
# LOGGING
# ==========================================

LOG_LEVEL = "INFO"

SAVE_TRADE_LOG = True