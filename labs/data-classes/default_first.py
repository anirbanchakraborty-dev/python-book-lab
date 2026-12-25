from dataclasses import dataclass

try:

    @dataclass
    class Song:
        """A song whose default comes too early."""

        seconds: int = 180
        title: str

except TypeError as error:
    print("TypeError:", error)
