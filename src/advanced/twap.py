import sys
import os
import time

# Add src/ to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from validator import validate_symbol, validate_quantity
from logger import logger


def twap(symbol, side, total_qty, chunks, delay):
    validate_symbol(symbol)
    validate_quantity(total_qty)

    qty_per_chunk = total_qty / chunks

    for i in range(chunks):
        logger.info(
            f"TWAP ORDER {i+1}/{chunks} | {symbol} | {side} | QTY={qty_per_chunk}"
        )
        print(f"TWAP chunk {i+1} executed")
        time.sleep(delay)


if __name__ == "__main__":
    symbol = sys.argv[1]
    side = sys.argv[2]
    qty = float(sys.argv[3])
    chunks = int(sys.argv[4])
    delay = int(sys.argv[5])

    twap(symbol, side, qty, chunks, delay)
