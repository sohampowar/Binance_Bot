import sys
import os

# Add src/ to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from validator import validate_symbol, validate_quantity, validate_price
from logger import logger


def grid(symbol, qty, low_price, high_price, levels):
    validate_symbol(symbol)
    validate_quantity(qty)
    validate_price(low_price)
    validate_price(high_price)

    step = (high_price - low_price) / levels

    for i in range(levels):
        buy_price = low_price + step * i
        sell_price = buy_price + step

        logger.info(
            f"GRID ORDER | {symbol} | BUY @ {buy_price} | SELL @ {sell_price}"
        )
        print(
            f"Grid level {i+1}: Buy @ {buy_price}, Sell @ {sell_price}"
        )


if __name__ == "__main__":
    symbol = sys.argv[1]
    qty = float(sys.argv[2])
    low = float(sys.argv[3])
    high = float(sys.argv[4])
    levels = int(sys.argv[5])

    grid(symbol, qty, low, high, levels)
