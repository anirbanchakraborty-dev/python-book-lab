import logging


def count_visits(lines: list[str]) -> dict[str, int]:
    """Count the visits of each person."""
    visits = {}
    for number, line in enumerate(lines, start=1):
        name = line.strip()
        logging.debug("line %d holds %r", number, name)
        if not name:
            logging.warning("line %d is empty", number)
            continue
        visits[name] = visits.get(name, 0) + 1
    logging.info("%d people counted", len(visits))
    return visits


logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
print(count_visits(["Anna", " Omar", "", "Anna"]))
