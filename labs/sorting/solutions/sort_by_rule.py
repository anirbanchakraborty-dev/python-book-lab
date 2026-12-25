"""Adds a rule to insertion sort, as key= does for sorted()."""


def sort_by_rule(items, rule):
    """Return the items in the order of rule(item)."""
    result = []
    for item in items:
        place = len(result)
        while place > 0 and rule(item) < rule(result[place - 1]):
            place -= 1
        result.insert(place, item)
    return result


runners = [("Mei", 54), ("Omar", 51), ("Anna", 54), ("Leo", 49)]
for name, seconds in sort_by_rule(runners, lambda runner: runner[1]):
    print(name, seconds)
print(sort_by_rule(runners, len) == sorted(runners, key=len))
print(sort_by_rule(["pear", "Fig", "apple"], str.lower))
