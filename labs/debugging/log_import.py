import logging

LINES = ["tea;2.50", "soup;six", "cake", "bread;3.20"]


def read_prices(lines: list[str]) -> dict[str, float]:
    """Return the price of each dish, and log every line left out."""
    prices = {}
    for number, line in enumerate(lines, start=1):
        logging.debug("line %d is %r", number, line)
        name, _, price = line.partition(";")
        try:
            prices[name] = float(price)
        except ValueError:
            logging.warning("line %d left out: %r", number, line)
    logging.info("%d of %d lines read", len(prices), len(lines))
    return prices


if __name__ == "__main__":
    logging.basicConfig(
        filename="import.log",
        encoding="utf-8",
        level=logging.INFO,
        format="%(levelname)s %(message)s",
    )
    print(read_prices(LINES))
