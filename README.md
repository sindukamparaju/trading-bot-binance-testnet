# Binance Futures Testnet Trading Bot

This is a simple Python CLI trading bot that places MARKET and LIMIT orders on Binance Futures Testnet (USDT-M).

## Setup
1. Install Python 3
2. Create virtual environment
3. Install dependencies
4. Add API keys to .env

## Run Examples
Market Order:
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

Limit Order:
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000

## Notes
- Testnet only
- No real funds used
