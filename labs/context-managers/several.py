"""Uses several managers on one line, and shows the order."""

from contextlib import contextmanager


@contextmanager
def box(name):
    print(f"open  {name}")
    try:
        yield
    finally:
        print(f"close {name}")


with box("outer"), box("inner"):
    print("      work")

print()
try:
    with (
        box("first"),
        box("second"),
        box("third"),
    ):
        raise RuntimeError("something broke")
except RuntimeError as error:
    print("caught:", error)
