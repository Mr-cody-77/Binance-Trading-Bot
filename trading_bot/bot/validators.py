import logging


def validate_order(symbol, side, order_type, quantity, price=None):
    """
    Validate trading order input
    """

    # Validate symbol
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Invalid trading symbol")

    # Convert symbol to uppercase

    # Validate side
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    # Validate order type
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")

    # Validate quantity
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")

    # LIMIT order validations
    if order_type == "LIMIT":

        # Price required
        if price is None:
            raise ValueError("LIMIT orders require price")

        # Price must be positive
        if price <= 0:
            raise ValueError("Price must be greater than 0")

    logging.info(
        f"Validation successful | "
        f"Symbol={symbol} | "
        f"Side={side} | "
        f"Type={order_type}"
    )
