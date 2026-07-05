# NIFTY AI TRADER PRO

## Changelog

---

# v0.1
### Initial Project
- Created project structure
- Added Upstox API integration
- Added configuration system
- Added logging
- Added basic project modules

---

# v0.2
### Live Market Data
- Connected to Upstox LTP API
- Live NIFTY price retrieval
- Implemented Candle Builder
- Added websocket test utilities

---

# v0.3
### Historical Data
- Added History Loader
- Automatic historical warm-up
- Intraday API fallback to Historical API
- Successfully loading approximately 8,250 candles

---

# v0.4
### Indicator Engine
Implemented:

- EMA 6
- EMA 20
- EMA 50
- EMA 200
- RSI
- ATR
- ADX
- VWAP
- Volume EMA20
- Heiken Ashi

Added AI Score calculation.

---

# v0.5
### Strategy Engine

Added:

- BUY signal
- SELL signal
- WAIT signal
- Trend detection
- AI score filtering

---

# v0.6
### Risk Management

Added:

- Risk Manager
- Entry calculation
- Stop Loss
- Target
- Trade sizing

---

# v0.7
### Core Stability

Fixed:

- indicator_engine.py indentation issues
- main_live.py startup sequence
- Historical warm-up
- Live indicator calculation
- Configuration improvements

Verified:

- Project compiles successfully
- Live NIFTY data working
- Indicator engine operational

---

# v0.8 (Current Development)

In Progress

- Paper Trading Engine
- Trade Journal
- Live Candle Synchronizer
- Code Audit
- Configuration cleanup

---

# Planned v0.9

- Option Selector
- Position Manager
- Trade Engine
- Daily Reports
- Performance Analytics

---

# Planned v1.0

Production Release

Features:

- Fully Automated Trading
- Upstox Order Execution
- Weekly Expiry Detection
- ATM Strike Selection
- Professional Dashboard
- CSV Reports
- Risk Controls
- Paper/Live Mode