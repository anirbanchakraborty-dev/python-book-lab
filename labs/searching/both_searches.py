"""Counts the looks of two ways to search 1,000 sorted numbers."""

from tables import show


def looks_from_the_start(numbers, wanted):
    looks = 0
    for number in numbers:
        looks += 1
        if number == wanted:
            break
    return looks


def looks_by_halving(numbers, wanted):
    looks = 0
    low = 0
    high = len(numbers) - 1
    while low <= high:
        middle = (low + high) // 2
        looks += 1
        if numbers[middle] == wanted:
            break
        if numbers[middle] < wanted:
            low = middle + 1
        else:
            high = middle - 1
    return looks


numbers = list(range(3, 3003, 3))
print(len(numbers), "numbers, from", numbers[0], "to", numbers[-1])
rows = []
for wanted in [3, 1500, 2190, 3000, 2000]:
    there = "yes" if wanted in numbers else "no"
    rows.append(
        [
            wanted,
            there,
            looks_from_the_start(numbers, wanted),
            looks_by_halving(numbers, wanted),
        ]
    )
show(["Wanted", "In the list", "From the start", "By halving"], rows)

print()
for name, count in [
    ("from the start", looks_from_the_start),
    ("by halving", looks_by_halving),
]:
    looks = [count(numbers, wanted) for wanted in numbers]
    print(f"{name}: at most {max(looks)}, on average {sum(looks) / len(looks)}")
