class Meal:
    """A meal from the menu."""

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def cost(self):
        """Return the price of the meal."""
        return self.price


class Delivery:
    """Any number of meals brought to one door for 4 more."""

    fee = 4

    def __init__(self, address, meals):
        self.address = address
        self.meals = meals

    def cost(self):
        """Return the price of all meals, with the fee added once."""
        return sum(meal.cost() for meal in self.meals) + self.fee


order = Delivery("8 Mill Lane", [Meal("soup", 7), Meal("curry", 12)])
print(order.cost())
