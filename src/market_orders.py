import sys
from validator import validate_symbol, validate_quantity
from logger import logger

def market_order(symbol, side, qty):
    validate_symbol(symbol)
    validate_quantity(qty)

    logger.info(f"MARKET ORDER | {symbol} | {side} | {qty}")
    print(f"Market order placed: {symbol} {side} {qty}")

if __name__ == "__main__":
    symbol = sys.argv[1]
    side = sys.argv[2]
    qty = float(sys.argv[3])
    market_order(symbol, side, qty)
