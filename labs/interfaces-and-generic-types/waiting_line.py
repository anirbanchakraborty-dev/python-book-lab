class WaitingLine[T]:
    """Things of one type, served in the order in which they came."""

    def __init__(self) -> None:
        self._waiting: list[T] = []

    def join(self, item: T) -> None:
        """Put one more at the end."""
        self._waiting.append(item)

    def serve(self) -> T:
        """Take out the one at the front and return it."""
        if not self._waiting:
            raise ValueError("nobody is waiting")
        return self._waiting.pop(0)

    def __len__(self) -> int:
        return len(self._waiting)


people = WaitingLine[str]()
people.join("Anna")
people.join("Omar")
print(people.serve().upper(), len(people))

numbers = WaitingLine[int]()
numbers.join(41)
print(numbers.serve() + 1, len(numbers))
