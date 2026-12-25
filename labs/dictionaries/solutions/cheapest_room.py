rooms = {
    "12": {"beds": 2, "price": 80},
    "14": {"beds": 1, "price": 55},
    "16": {"beds": 2, "price": 75},
    "20": {"beds": 4, "price": 130},
}


def cheapest(beds):
    """Return the cheapest room with enough beds, or "" if there is none."""
    best = ""
    for number, room in rooms.items():
        if room["beds"] >= beds:
            if best == "" or room["price"] < rooms[best]["price"]:
                best = number
    return best


assert cheapest(1) == "14"
assert cheapest(5) == ""
print("Two beds: room", cheapest(2))
print("Three beds: room", cheapest(3))
