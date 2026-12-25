"""A small suppress, which hides only the errors it was given."""


class Ignore:
    def __init__(self, *kinds):
        self.kinds = kinds

    def __enter__(self):
        return self

    def __exit__(self, kind, error, trace):
        return kind is not None and issubclass(kind, self.kinds)


prices = {"tea": 3}
with Ignore(KeyError):
    print(prices["tea"])
    print(prices["milk"])
print("the missing price was expected")

try:
    with Ignore(KeyError):
        print(prices["tea"] / 0)
except ZeroDivisionError as error:
    print("not hidden:", error)

with Ignore(LookupError):
    print(prices["bread"])
print("a KeyError is a kind of LookupError:", issubclass(KeyError, LookupError))
