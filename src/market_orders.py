import argparse
from common import make_client, logger
from binance.exceptions import BinanceAPIException

def validate_symbol(symbol: str):
    if not symbol or not symbol.isalnum():
        raise ValueError("Symbol must be alphanumeric, e.g., BTCUSDT")
    return symbol.upper()

def place_market_order(client, symbol: str, side: str, quantity: float):
    side = side.upper()
    if side not in ("BUY", "SELL"):
        raise ValueError("side must be BUY or SELL")
    if quantity <= 0:
        raise ValueError("quantity must be > 0")

    logger.info("API CALL -> market order %s %s %s", symbol, side, quantity)
    try:
        resp = client.futures_create_order(
            symbol=symbol,
            side=side,
            type='MARKET',
            quantity=quantity
        )
        logger.info("API RESP <- %s", resp)
        return resp
    except BinanceAPIException as e:
        logger.error("BinanceAPIException: %s", e)
        raise

def main():
    parser = argparse.ArgumentParser(description="Place a market order on Binance Futures Testnet")
    parser.add_argument("symbol", help="Trading symbol, e.g., BTCUSDT")
    parser.add_argument("side", choices=["BUY","SELL"], help="BUY or SELL")
    parser.add_argument("quantity", type=float, help="Quantity in contract units")
    args = parser.parse_args()

    symbol = validate_symbol(args.symbol)
    client = make_client()
    res = place_market_order(client, symbol, args.side, args.quantity)
    print("Order response:", res)

if __name__ == "__main__":
    main()
