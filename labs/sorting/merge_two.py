"""Merges two sorted rows of cards, one card at a time."""


def text(cards):
    return " ".join(str(card) for card in cards) or "empty"


left = [2, 4, 7, 9]
right = [1, 3, 6, 8]
merged = []
comparisons = 0
print("left:", text(left), " right:", text(right))
i = j = 0
while i < len(left) and j < len(right):
    comparisons += 1
    if right[j] < left[i]:
        merged.append(right[j])
        j += 1
    else:
        merged.append(left[i])
        i += 1
    print(
        f"left: {text(left[i:]):<8} right: {text(right[j:]):<8} merged: {text(merged)}"
    )
merged = merged + left[i:] + right[j:]
print("the rest is added:", text(merged))
print(comparisons, "comparisons")
