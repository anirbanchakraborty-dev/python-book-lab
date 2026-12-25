import json

before = {"seat": (3, "B"), 7: "seven", "price": 2.0}
after = json.loads(json.dumps(before))
print(before)
print(after)
print(after == before)
