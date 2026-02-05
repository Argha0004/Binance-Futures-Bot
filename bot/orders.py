import os
import time
from dotenv import load_dotenv
from bot.client import BinanceFuturesClient
from bot.logging_config import setup_logger


class OrderService:
    def __init__(self):
        load_dotenv()

        self.logger = setup_logger(self.__class__.__name__)
        self.dry_run = os.getenv("DRY_RUN", "false").lower() == "true"

        if self.dry_run:
            self.client = None
            self.logger.info("DRY-RUN mode enabled: orders will be simulated")
        else:
            self.client = BinanceFuturesClient().client

    def _mock_order(self, symbol, side, order_type, quantity, price=None):
        order_id = int(time.time() * 1000)
        return {
            "orderId": order_id,
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "price": price if price else "MARKET",
            "origQty": quantity,
            "status": "FILLED",
            "dryRun": True
        }

    def place_market_order(self, symbol, side, quantity):
        self.logger.info(
            f"Placing MARKET order | Symbol={symbol}, Side={side}, Qty={quantity}"
        )

        if self.dry_run:
            order = self._mock_order(symbol, side, "MARKET", quantity)
            self.logger.info(
                f"DRY-RUN MARKET order executed | OrderId={order['orderId']}"
            )
            return order

        order = self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        self.logger.info(f"MARKET order placed | OrderId={order['orderId']}")
        return order

    def place_limit_order(self, symbol, side, quantity, price):
        self.logger.info(
            f"Placing LIMIT order | Symbol={symbol}, Side={side}, Qty={quantity}, Price={price}"
        )

        if self.dry_run:
            order = self._mock_order(symbol, side, "LIMIT", quantity, price)
            self.logger.info(
                f"DRY-RUN LIMIT order executed | OrderId={order['orderId']}"
            )
            return order

        order = self.client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        self.logger.info(f"LIMIT order placed | OrderId={order['orderId']}")
        return order