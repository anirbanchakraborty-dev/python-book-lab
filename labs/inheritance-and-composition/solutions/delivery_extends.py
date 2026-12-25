class Meal:
    """A meal from the menu."""

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def cost(self):
        """Return the price of the meal."""
        return self.price


class DeliveredMeal(Meal):
    """A meal that is brought to the door for 4 more."""

    fee = 4

    def cost(self):
        """Return the price with the fee."""
        return super().cost() + self.fee


order = [DeliveredMeal("soup", 7), DeliveredMeal("curry", 12)]
print(sum(meal.cost() for meal in order))
