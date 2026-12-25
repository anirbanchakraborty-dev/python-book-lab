rooms = {
    "12": {"beds": 2, "price": 80},
    "14": {"beds": 1, "price": 55},
    "20": {"beds": 4, "price": 130},
}

print(rooms["20"])
print(rooms["20"]["beds"])

rooms["14"]["price"] = 60
for number, room in rooms.items():
    print(f"Room {number}: beds {room['beds']}, price {room['price']}")
