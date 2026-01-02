import sys
import os

# Add src/ to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from validator import validate_symbol, validate_quantity, validate_price
from logger import logger


def oco(symbol, qty, take_profit, stop_loss):
    validate_symbol(symbol)
    validate_quantity(qty)
    validate_price(take_profit)
    validate_price(stop_loss)

    logger.info(
        f"OCO ORDER | {symbol} | QTY={qty} | TP={take_profit} | SL={stop_loss}"
    )
    print("OCO order placed successfully")


if __name__ == "__main__":
    symbol = sys.argv[1]
    qty = float(sys.argv[2])
    tp = float(sys.argv[3])
    sl = float(sys.argv[4])

    oco(symbol, qty, tp, sl)
