import json
from datetime import date
from decimal import Decimal

order = {"day": date(2027, 3, 2), "price": Decimal("3.20")}
try:
    print(json.dumps(order))
except TypeError as error:
    print("TypeError:", error)

ready = {"day": order["day"].isoformat(), "price": str(order["price"])}
print(json.dumps(ready))

again = json.loads(json.dumps(ready))
print(date.fromisoformat(again["day"]), Decimal(again["price"]))
