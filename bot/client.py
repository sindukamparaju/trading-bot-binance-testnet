import os
from binance.client import Client
from dotenv import load_dotenv
from bot.logging_config import logger

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")

if not API_KEY or not API_SECRET:
    raise Exception("API keys not found in .env file")

def get_client():
    try:
        client = Client(API_KEY, API_SECRET)
        client.FUTURES_URL = "https://testnet.binancefuture.com"
        logger.info("Connected to Binance Futures Testnet")
        return client
    except Exception as e:
        logger.error(f"Failed to connect to Binance: {e}")
        raise
