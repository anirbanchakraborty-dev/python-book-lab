"""Counts the work of both methods."""


def comparisons(cards: list[int]) -> int:
    """Count how often a card is compared with the largest so far."""
    count = 0
    largest = cards[0]
    for card in cards[1:]:
        count += 1
        if card > largest:
            largest = card
    return count


def looks(numbers: list[int], wanted: int) -> int:
    """Count the numbers looked at while halving."""
    count = 0
    low = 0
    high = len(numbers) - 1
    while low <= high:
        middle = (low + high) // 2
        count += 1
        if numbers[middle] == wanted:
            break
        if numbers[middle] < wanted:
            low = middle + 1
        else:
            high = middle - 1
    return count


print("5 cards:", comparisons([5, 8, 2, 9, 4]), "comparisons")
numbers = list(range(3, 3003, 3))
print("1000 cards:", comparisons(numbers), "comparisons")
for wanted in [3, 1500, 2190, 3000, 2000]:
    print(f"looking for {wanted}: {looks(numbers, wanted)} looks")
