"""Makes functions that remember the names around them."""


def make_price(tax):
    """Return a function that adds this tax, in percent."""

    def with_tax(price):
        return price + price * tax / 100

    return with_tax


food = make_price(5)
books = make_price(10)
print("food:", food(200))
print("books:", books(200))
print("two functions:", food is not books)
print("food remembers:", food.__closure__[0].cell_contents)
print("books remembers:", books.__closure__[0].cell_contents)
