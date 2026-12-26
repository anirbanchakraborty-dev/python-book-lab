"""Answers the questions to ask of a new language, for Python."""

print("7 / 2 is", 7 / 2)
print("7 // 2 is", 7 // 2)
print("-7 // 2 is", -7 // 2)

print("2 ** 53 + 1 is", 2**53 + 1)

print("length of café:", len("café"))

cards = []
if cards:
    print("an empty list counts as true")
else:
    print("an empty list counts as false")

first = [5, 8]
second = first
second[0] = 99
print("after a change through the second name:", first[0])

print("the item at position -1:", first[-1])

print("1 == '1' is", 1 == "1")
print("3 > 2 > 1 is", 3 > 2 > 1)
