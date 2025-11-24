import time
from common import logger

def twap(client, symbol, side, total_qty, slices, interval_seconds):
    if slices <= 0:
        raise ValueError("slices must be > 0")
    if total_qty <= 0:
        raise ValueError("total_qty must be > 0")
    slice_qty = round(total_qty / slices, 6)
    orders = []
    for i in range(slices):
        logger.info("TWAP slice %d/%d: placing %s %s %s", i+1, slices, symbol, side, slice_qty)
        resp = client.futures_create_order(symbol=symbol, side=side, type='MARKET', quantity=slice_qty)
        logger.info("RESP <- %s", resp)
        orders.append(resp)
        if i < slices - 1:
            time.sleep(interval_seconds)
    return orders
