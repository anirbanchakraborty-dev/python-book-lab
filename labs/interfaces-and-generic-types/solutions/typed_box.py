class Box[T]:
    """A box that is empty or holds one thing."""

    def __init__(self) -> None:
        self._content: list[T] = []

    def put(self, thing: T) -> None:
        """Put a thing in, if the box is empty."""
        if self._content:
            raise ValueError("the box is full")
        self._content.append(thing)

    def take(self) -> T:
        """Take the thing out."""
        if not self._content:
            raise ValueError("the box is empty")
        return self._content.pop()


names = Box[str]()
names.put("Anna")
print(names.take().upper())

numbers = Box[int]()
numbers.put(41)
try:
    numbers.put(42)
except ValueError as error:
    print("Refused:", error)
print(numbers.take() + 1)
try:
    numbers.take()
except ValueError as error:
    print("Refused:", error)
