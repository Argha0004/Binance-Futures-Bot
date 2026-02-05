import os
from binance.client import Client
from dotenv import load_dotenv
from bot.logging_config import setup_logger


class BinanceFuturesClient:
    def __init__(self):
        load_dotenv()

        self.logger = setup_logger(self.__class__.__name__)

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        base_url = os.getenv("BINANCE_BASE_URL")

        if not api_key or not api_secret:
            raise ValueError("API key/secret not found in environment variables")

        self.client = Client(api_key, api_secret)
        self.client.FUTURES_URL = base_url + "/fapi"

        self.logger.info("Binance Futures client initialized")

    def ping(self):
        """
        Simple connectivity check with Binance Futures Testnet.
        """
        try:
            response = self.client.futures_ping()
            self.logger.info("Ping successful")
            return response
        except Exception as e:
            self.logger.error(f"Ping failed: {e}")
            raise
