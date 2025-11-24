from common import logger

def place_oco_emulated(client, symbol, side, quantity, tp_price, sl_price):
    side = side.upper()
    if side not in ("BUY", "SELL"):
        raise ValueError("side must be BUY or SELL")
    if quantity <= 0 or tp_price <= 0 or sl_price <= 0:
        raise ValueError("quantity, tp_price, sl_price must be > 0")

    logger.info("Emulated OCO -> symbol=%s side=%s qty=%s TP=%s SL=%s", symbol, side, quantity, tp_price, sl_price)
    tp_side = "SELL" if side == "BUY" else "BUY"

    tp = client.futures_create_order(symbol=symbol, side=tp_side, type='LIMIT', quantity=quantity, price=str(tp_price), timeInForce='GTC')
    logger.info("TP order placed: %s", tp)

    sl = client.futures_create_order(symbol=symbol, side=tp_side, type='STOP_MARKET', stopPrice=str(sl_price), closePosition=False, quantity=quantity)
    logger.info("SL order placed: %s", sl)

    return {"tp_order": tp, "sl_order": sl}
