"""Predicts what two objects see when a list belongs to the class."""


class Basket:
    items = []
    label = "basket"


anna = Basket()
omar = Basket()

anna.label = "Anna's basket"
print("label:", anna.label, "and", omar.label)

anna.items.append("tea")
print("items:", anna.items, "and", omar.items)

anna.items = ["bread"]
print("items:", anna.items, "and", omar.items)
print("the objects hold:", vars(anna), "and", vars(omar))
