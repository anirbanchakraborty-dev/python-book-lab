class ShopError(Exception):
    """Anything that can go wrong in the shop."""


class SoldOut(ShopError):
    """A thing is not on the shelf."""


class UnknownItem(ShopError):
    """The shop never sells such a thing."""


STOCK = {"tea": 2, "honey": 0}


def buy(item):
    """Take one item from the shelf."""
    if item not in STOCK:
        raise UnknownItem(f"this shop does not sell {item}")
    if STOCK[item] == 0:
        raise SoldOut(f"the shop has run out of {item}")
    STOCK[item] -= 1
    return item


for wish in ["tea", "honey", "nails"]:
    try:
        print("Bought:", buy(wish))
    except SoldOut as error:
        print("Come back tomorrow:", error)
    except ShopError as error:
        print("Sorry:", error)
