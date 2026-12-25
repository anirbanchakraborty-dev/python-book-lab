"""Asks Python for the hash of a few values."""

print(hash(7), hash(7.0), hash(True), hash(-3))
print("-1 and -2 have the same hash:", hash(-1), hash(-2))
print("and a dictionary still tells them apart:", {-1: "one", -2: "two"})
print(hash("tea") == hash("t" + "ea"), "for equal texts")
print(hash((3, 4)) == hash((3, 4)), "for equal tuples")
try:
    hash([3, 4])
except TypeError as error:
    print("a list:", error)
