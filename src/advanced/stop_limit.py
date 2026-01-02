import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from validator import validate_symbol, validate_quantity, validate_price
from logger import logger

def stop_limit(symbol, side, qty, stop_price, limit_price):
    validate_symbol(symbol)
    validate_quantity(qty)
    validate_price(stop_price)
    validate_price(limit_price)

    logger.info(
        f"STOP-LIMIT | {symbol} | {side} | QTY={qty} | STOP={stop_price} | LIMIT={limit_price}"
    )
    print("Stop-Limit order placed")

if __name__ == "__main__":
    symbol = sys.argv[1]
    side = sys.argv[2]
    qty = float(sys.argv[3])
    stop_price = float(sys.argv[4])
    limit_price = float(sys.argv[5])
    stop_limit(symbol, side, qty, stop_price, limit_price)
