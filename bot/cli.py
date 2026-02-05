import sys
from bot.orders import OrderService

def main():
    if len(sys.argv) < 4:
        print("Usage: python -m bot.cli <buy|sell> <symbol> <quantity> [price]")
        return

    side = sys.argv[1].upper()
    symbol = sys.argv[2].upper()
    qty = float(sys.argv[3])
    price = float(sys.argv[4]) if len(sys.argv) == 5 else None

    service = OrderService()

    if price:
        result = service.place_limit_order(symbol, side, qty, price)
    else:
        result = service.place_market_order(symbol, side, qty)

    print(result)

if __name__ == "__main__":
    main()
