rooms = {"Lina": 14, "Omar": 20, "Petra": 12}

guests = {room: name for name, room in rooms.items()}
print(guests)

upstairs = {name: room for name, room in rooms.items() if room >= 14}
print(upstairs)
