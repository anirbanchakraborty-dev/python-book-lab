stations = ["Quay", "Mill Lane", "Castle", "Airport"]
minutes = [0, 4, 9, 21]

print(list(zip(stations, minutes)))
for station, minute in zip(stations, minutes):
    print(f"{station:<10}{minute:>3} min")
