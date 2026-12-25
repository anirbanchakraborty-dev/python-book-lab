"""Uses map, filter and partial, beside the comprehensions that do the same."""

from functools import partial

typed = ["12", "7", "tea", "30"]

print("filter:", list(filter(str.isdecimal, typed)))
print("comprehension:", [text for text in typed if text.isdecimal()])

numbers = list(map(int, filter(str.isdecimal, typed)))
print("map after filter:", numbers)
print("map with two lists:", list(map(max, [3, 9, 4], [5, 2, 4])))

in_hours = map(lambda minutes: minutes / 60, [90, 30])
print("map waits, like a generator:", type(in_hours).__name__, next(in_hours))

from_binary = partial(int, base=2)
print("partial:", from_binary("101"), list(map(from_binary, ["10", "111"])))
print("it keeps:", from_binary.func.__name__, from_binary.keywords)
