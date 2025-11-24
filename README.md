# [Your Name] - Binance Bot

## Overview
Simple CLI-based trading bot for Binance USDT-M Futures (Testnet).
Supports: Market, Limit. Bonus: Stop-Limit, OCO (emulated), TWAP.

## Prerequisites
- Python 3.8+
- Testnet account + API keys
- `.env` with BINANCE_API_KEY, BINANCE_API_SECRET, TESTNET_BASE_URL

## Install
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage examples
Market buy:
```bash
python src/market_orders.py BTCUSDT BUY 0.001
```

Limit sell:
```bash
python src/limit_orders.py BTCUSDT SELL 0.001 55000
```

TWAP example:
```bash
python -c "from src.advanced.twap import twap; from src.common import make_client; twap(make_client(), 'BTCUSDT','BUY',0.01,5,10)"
```

## Logging
See `bot.log` for structured logs of API calls and responses.

## Notes
- This project targets Binance Futures Testnet. Adjust client settings per python-binance version if you encounter endpoint errors.
