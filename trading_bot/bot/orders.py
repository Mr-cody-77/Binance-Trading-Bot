from binance.exceptions import BinanceAPIException

from bot.client import client

import logging


def place_market_order(symbol, side, quantity):
    """
    Place a MARKET order on Binance Futures Testnet
    """

    try:
        logging.info(
            f"Placing MARKET order | Symbol={symbol} | Side={side} | Quantity={quantity}"
        )

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logging.info(f"MARKET order successful | Response={order}")

        return order

    except BinanceAPIException as e:
        logging.error(f"Binance API Error: {e}")
        raise

    except Exception as e:
        logging.error(f"Unexpected Error: {e}")
        raise


def place_limit_order(symbol, side, quantity, price):
    """
    Place a LIMIT order on Binance Futures Testnet
    """

    try:
        logging.info(
            f"Placing LIMIT order | Symbol={symbol} | Side={side} | Quantity={quantity} | Price={price}"
        )

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logging.info(f"LIMIT order successful | Response={order}")

        return order

    except BinanceAPIException as e:
        logging.error(f"Binance API Error: {e}")
        raise

    except Exception as e:
        logging.error(f"Unexpected Error: {e}")
        raise