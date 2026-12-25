seats = {}
seats[(3, "B")] = "Lina"
seats[(3, "C")] = "Omar"
print(seats)
print(seats[(3, "B")])
print(seats.get((4, "A"), "free"))
