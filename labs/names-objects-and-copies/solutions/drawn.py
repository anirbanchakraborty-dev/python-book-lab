first = [1, 2]
second = first
third = first.copy()
second.append(3)
third = third + [4]
first = second[1:]
print(first)
print(second)
print(third)
print(first is second)
