"""Sorts a row of cards by merging, and shows each split and each merge."""


def text(cards):
    return " ".join(str(card) for card in cards)


def merge(left, right):
    """Return one sorted row from two, and the comparisons it took."""
    merged = []
    comparisons = 0
    i = j = 0
    while i < len(left) and j < len(right):
        comparisons += 1
        if right[j] < left[i]:
            merged.append(right[j])
            j += 1
        else:
            merged.append(left[i])
            i += 1
    return merged + left[i:] + right[j:], comparisons


def merge_sort(cards, level=0):
    """Return the row in order, and the comparisons it took."""
    if len(cards) < 2:
        return cards, 0
    indent = "    " * level
    middle = len(cards) // 2
    print(f"{indent}split {text(cards[:middle])} | {text(cards[middle:])}")
    left, first = merge_sort(cards[:middle], level + 1)
    right, second = merge_sort(cards[middle:], level + 1)
    merged, third = merge(left, right)
    print(f"{indent}merge {text(merged)}, comparisons {third}")
    return merged, first + second + third


cards, comparisons = merge_sort([7, 2, 9, 4, 8, 1, 6, 3])
print("sorted:", text(cards))
print("comparisons:", comparisons)
