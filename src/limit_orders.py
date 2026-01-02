import sys
from validator import validate_symbol, validate_quantity, validate_price
from logger import logger

def limit_order(symbol, side, qty, price):
    validate_symbol(symbol)
    validate_quantity(qty)
    validate_price(price)

    logger.info(f"LIMIT ORDER | {symbol} | {side} | {qty} @ {price}")
    print(f"Limit order placed at {price}")

if __name__ == "__main__":
    symbol = sys.argv[1]
    side = sys.argv[2]
    qty = float(sys.argv[3])
    price = float(sys.argv[4])
    limit_order(symbol, side, qty, price)
