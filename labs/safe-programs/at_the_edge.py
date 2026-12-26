"""Checks an order where it enters, so the rest of the program can trust it."""

import json
from dataclasses import dataclass

MENU = {"tea": 30, "samosa": 15}
LONGEST = 200  # characters


@dataclass(frozen=True)
class Order:
    item: str
    count: int


def read_order(text):
    """Return an Order made from JSON, or raise ValueError saying what is wrong."""
    if len(text) > LONGEST:
        raise ValueError("the message is too long")
    try:
        found = json.loads(text)
    except ValueError:
        raise ValueError("the message is not JSON") from None
    if not isinstance(found, dict) or set(found) != {"item", "count"}:
        raise ValueError("the message needs an item and a count, and nothing else")
    item, count = found["item"], found["count"]
    if not isinstance(item, str) or item not in MENU:
        raise ValueError("the item is not on the menu")
    if type(count) is not int or not 1 <= count <= 20:
        raise ValueError("the count must be a whole number from 1 to 20")
    return Order(item, count)


def bill(order):
    return MENU[order.item] * order.count


for message in [
    '{"item": "tea", "count": 2}',
    "two teas please",
    '{"item": "tea", "count": 2, "price": 1}',
    '{"item": "coffee", "count": 2}',
    '{"item": "tea", "count": -5}',
    '{"item": "tea", "count": "2"}',
    '{"item": "tea", "count": true}',
    '{"item": "' + "tea" * 100 + '", "count": 1}',
]:
    print(message if len(message) < 50 else message[:20] + "...")
    try:
        print("   accepted, the bill is", bill(read_order(message)))
    except ValueError as error:
        print("   refused:", error)
