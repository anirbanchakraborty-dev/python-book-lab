import json

TEXT = """
[
  {"type": "sale", "item": "tea", "count": 2, "price": 3},
  {"type": "sale", "item": "cake", "price": 4},
  {"type": "refund", "amount": 3},
  {"type": "sale", "item": "tea", "count": "two", "price": 3},
  {"type": "note", "text": "closed early"},
  17
]
"""

total = 0
for number, record in enumerate(json.loads(TEXT), start=1):
    match record:
        case {"type": "sale", "count": int(count), "price": int(price)}:
            total += count * price
        case {"type": "sale", "count": count, "price": int(price)}:
            print(f"Record {number}: the count {count!r} is no whole number")
        case {"type": "sale", "price": int(price)}:
            total += price
        case {"type": "refund", "amount": int(amount)}:
            total -= amount
        case {"type": kind}:
            print(f"Record {number}: this {kind} cannot be counted")
        case _:
            print(f"Record {number}: {record} is not a record")
print("Total:", total)
