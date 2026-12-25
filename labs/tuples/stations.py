stations = ["Quay", "Mill Lane", "Castle", "Airport"]

for position, station in enumerate(stations):
    print(position, station)

print()
for number, station in enumerate(stations, start=1):
    print(f"Stop {number}: {station}")
