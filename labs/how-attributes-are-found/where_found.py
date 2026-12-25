"""Prints where each attribute of an object is found."""


class Account:
    currency = "euro"

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def describe(self):
        return f"{self.owner} has {self.balance}"


class SavingsAccount(Account):
    rate = 2


def search(thing, name):
    """Look in the object, then in its class and each parent class."""
    print(f"{name}:")
    places = [("the object", vars(thing))]
    for cls in type(thing).__mro__:
        places.append((cls.__name__, vars(cls)))
    for place, names in places:
        if name in names:
            print(f"  {place}: found")
            return
        print(f"  {place}: no")
    print("  AttributeError")


savings = SavingsAccount("Anna", 50)
for name in ["balance", "rate", "describe", "__str__", "color"]:
    search(savings, name)

savings.rate = 3
print("After savings.rate = 3")
search(savings, "rate")
print("the class still has", SavingsAccount.rate)
