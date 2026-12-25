def weight_price(kg):
    """Return the part of the price that depends on the weight."""
    print("    enter weight_price: kg", kg)
    price = 4 if kg <= 2 else 9
    print("    leave weight_price: returns", price)
    return price


def parcel_price(kg, express):
    """Return the price of sending a parcel."""
    print("enter parcel_price: kg", kg, "express", express)
    price = weight_price(kg)
    if express:
        price *= 2
    print("leave parcel_price: returns", price)
    return price


print(parcel_price(1, False) + parcel_price(5, True))
