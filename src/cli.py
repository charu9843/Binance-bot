import argparse
from common import make_client, logger
from market_orders import place_market_order, validate_symbol as v_sym_market
from limit_orders import place_limit_order, validate_symbol as v_sym_limit
from advanced.twap import twap
from advanced.oco import place_oco_emulated
from advanced.stop_limit import place_stop_limit

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Bot CLI")
    sub = parser.add_subparsers(dest="cmd", required=True)

    m = sub.add_parser("market", help="Place market order")
    m.add_argument("symbol"); m.add_argument("side", choices=["BUY","SELL"]); m.add_argument("quantity", type=float)

    l = sub.add_parser("limit", help="Place limit order")
    l.add_argument("symbol"); l.add_argument("side", choices=["BUY","SELL"]); l.add_argument("quantity", type=float); l.add_argument("price", type=float)

    t = sub.add_parser("twap", help="TWAP: split an order")
    t.add_argument("symbol"); t.add_argument("side", choices=["BUY","SELL"]); t.add_argument("total_qty", type=float); t.add_argument("slices", type=int); t.add_argument("interval", type=float, help="seconds between slices")

    o = sub.add_parser("oco", help="Emulated OCO: place TP and SL")
    o.add_argument("symbol"); o.add_argument("side", choices=["BUY","SELL"]); o.add_argument("quantity", type=float); o.add_argument("tp", type=float); o.add_argument("sl", type=float)

    s = sub.add_parser("stoplimit", help="Place stop-limit style order (may vary by API)")
    s.add_argument("symbol"); s.add_argument("side", choices=["BUY","SELL"]); s.add_argument("quantity", type=float); s.add_argument("stop_price", type=float); s.add_argument("limit_price", type=float)

    args = parser.parse_args()
    client = make_client()

    if args.cmd == "market":
        symbol = v_sym_market(args.symbol)
        resp = place_market_order(client, symbol, args.side, args.quantity)
        print(resp)
    elif args.cmd == "limit":
        symbol = v_sym_limit(args.symbol)
        resp = place_limit_order(client, symbol, args.side, args.quantity, args.price)
        print(resp)
    elif args.cmd == "twap":
        symbol = args.symbol.upper()
        res = twap(client, symbol, args.side, args.total_qty, args.slices, args.interval)
        print("TWAP responses:", res)
    elif args.cmd == "oco":
        symbol = args.symbol.upper()
        res = place_oco_emulated(client, args.symbol.upper(), args.side, args.quantity, args.tp, args.sl)
        print("OCO placed (emulated):", res)
    elif args.cmd == "stoplimit":
        symbol = args.symbol.upper()
        res = place_stop_limit(client, symbol, args.side, args.quantity, args.stop_price, args.limit_price)
        print("Stop-limit resp:", res)

if __name__ == "__main__":
    main()
