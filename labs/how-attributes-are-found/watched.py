"""A descriptor: an object in a class that answers for an attribute."""


class Watched:
    """Report each time an attribute is read or changed."""

    def __set_name__(self, owner, name):
        print(f"{owner.__name__}.{name} is a Watched")
        self.name = name

    def __get__(self, thing, owner):
        value = vars(thing)[self.name]
        print(f"  read {self.name}, {value}")
        return value

    def __set__(self, thing, value):
        print(f"  set {self.name} to {value}")
        vars(thing)[self.name] = value


class Account:
    balance = Watched()

    def __init__(self, balance):
        self.balance = balance


anna = Account(50)
anna.balance += 20
print("the object holds", vars(anna))
