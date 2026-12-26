"""Takes the price from the shop's own list, and checks the count."""

PRICES = {"tea": 30, "samosa": 15}


def bill(form):
    if form.get("item") not in PRICES:
        raise ValueError("that is not on the menu")
    try:
        count = int(form.get("count", ""))
    except ValueError:
        raise ValueError("the count is not a whole number") from None
    if not 1 <= count <= 20:
        raise ValueError("the count must be from 1 to 20")
    return PRICES[form["item"]] * count


for form in [
    {"item": "samosa", "price": "15", "count": "4"},
    {"item": "samosa", "price": "1", "count": "4"},
    {"item": "samosa", "price": "15", "count": "-4"},
    {"item": "samosa", "count": "four"},
    {"item": "gold", "count": "1"},
]:
    try:
        print(form, "-> to pay:", bill(form))
    except ValueError as error:
        print(form, "-> refused:", error)
