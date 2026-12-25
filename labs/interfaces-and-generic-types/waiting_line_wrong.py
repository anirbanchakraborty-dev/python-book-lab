class WaitingLine[T]:
    """Things of one type, served in the order in which they came."""

    def __init__(self) -> None:
        self._waiting: list[T] = []

    def join(self, item: T) -> None:
        """Put one more at the end."""
        self._waiting.append(item)

    def __len__(self) -> int:
        return len(self._waiting)


numbers = WaitingLine[int]()
numbers.join(41)
numbers.join("Anna")
print(len(numbers))
