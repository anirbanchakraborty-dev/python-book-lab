from typing import Protocol


class HasLength(Protocol):
    """Anything that works with len()."""

    def __len__(self) -> int: ...


def longest[T: HasLength](items: list[T]) -> T:
    """Return the item with the greatest length."""
    return max(items, key=len)


print(longest(["tea", "honey", "milk"]).upper())
print(longest([[1, 2], [3, 4, 5]])[0] + 1)
