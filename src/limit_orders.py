import argparse
from common import make_client, logger
from binance.exceptions import BinanceAPIException

def validate_symbol(symbol: str):
    if not symbol or not symbol.isalnum():
        raise ValueError("Symbol must be alphanumeric, e.g., BTCUSDT")
    return symbol.upper()

def place_limit_order(client, symbol: str, side: str, quantity: float, price: float, timeInForce='GTC'):
    side = side.upper()
    if side not in ("BUY", "SELL"):
        raise ValueError("side must be BUY or SELL")
    if quantity <= 0:
        raise ValueError("quantity must be > 0")
    if price <= 0:
        raise ValueError("price must be > 0")

    logger.info("API CALL -> limit order %s %s %s @ %s", symbol, side, quantity, price)
    try:
        resp = client.futures_create_order(
            symbol=symbol,
            side=side,
            type='LIMIT',
            timeInForce=timeInForce,
            quantity=quantity,
            price=str(price)
        )
        logger.info("API RESP <- %s", resp)
        return resp
    except BinanceAPIException as e:
        logger.error("BinanceAPIException: %s", e)
        raise

def main():
    parser = argparse.ArgumentParser(description="Place a limit order on Binance Futures Testnet")
    parser.add_argument("symbol", help="Trading symbol, e.g., BTCUSDT")
    parser.add_argument("side", choices=["BUY","SELL"], help="BUY or SELL")
    parser.add_argument("quantity", type=float, help="Quantity in contract units")
    parser.add_argument("price", type=float, help="Limit price")
    args = parser.parse_args()

    symbol = validate_symbol(args.symbol)
    client = make_client()
    res = place_limit_order(client, symbol, args.side, args.quantity, args.price)
    print("Order response:", res)

if __name__ == "__main__":
    main()
