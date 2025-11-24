import os
import logging
from dotenv import load_dotenv
from binance import Client

load_dotenv()

API_KEY = os.getenv("BINANCE_API_KEY")
API_SECRET = os.getenv("BINANCE_API_SECRET")
TESTNET_BASE = os.getenv("TESTNET_BASE_URL", "https://testnet.binancefuture.com")

# Logging setup
LOGFILE = os.path.join(os.path.dirname(__file__), "..", "bot.log")
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(name)s: %(message)s',
    handlers=[
        logging.FileHandler(LOGFILE),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("binance_bot")

def make_client():
    if not API_KEY or not API_SECRET:
        logger.error("API_KEY or API_SECRET not set in environment")
        raise EnvironmentError("Please set BINANCE_API_KEY and BINANCE_API_SECRET in .env")
    client = Client(API_KEY, API_SECRET)
    try:
        client.API_URL = TESTNET_BASE
    except Exception:
        logger.debug("Could not set client.API_URL; your python-binance may ignore it.")
    return client
