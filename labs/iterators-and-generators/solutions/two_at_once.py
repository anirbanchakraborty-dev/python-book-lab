"""Predicts what zip does with one iterator given to it twice."""

letters = ["a", "b", "c", "d", "e"]

same = iter(letters)
print("one iterator twice: ", list(zip(same, same)))
print("two iterators:      ", list(zip(iter(letters), iter(letters))))
print("left in the first:  ", list(same))
