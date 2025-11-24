from common import logger

def place_stop_limit(client, symbol, side, quantity, stop_price, limit_price, timeInForce='GTC'):
    side = side.upper()
    if side not in ("BUY", "SELL"):
        raise ValueError("side must be BUY or SELL")
    if any(x <= 0 for x in (quantity, stop_price, limit_price)):
        raise ValueError("quantity and prices must be > 0")

    params = {
        "symbol": symbol,
        "side": side,
        "type": "STOP",
        "quantity": quantity,
        "stopPrice": str(stop_price),
        "price": str(limit_price),
        "timeInForce": timeInForce
    }
    logger.info("PLACE STOP-LIMIT -> %s", params)
    resp = client.futures_create_order(**params)
    logger.info("RESP <- %s", resp)
    return resp
