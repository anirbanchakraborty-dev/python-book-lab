stations = ["Quay", "Mill Lane", "Castle", "Airport"]
minutes = [0, 4, 9]

for station, minute in zip(stations, minutes):
    print(station, minute)

print()
for station, minute in zip(stations, minutes, strict=True):
    print(station, minute)
