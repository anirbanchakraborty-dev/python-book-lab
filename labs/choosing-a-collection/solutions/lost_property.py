found = [("glove", "bus 9"), ("umbrella", "bus 25"), ("glove", "bus 101")]

places = {}
for thing, place in found:
    if thing not in places:
        places[thing] = []
    places[thing].append(place)

for thing in ["glove", "hat"]:
    print(f"{thing}: {', '.join(places.get(thing, ['not found']))}")
