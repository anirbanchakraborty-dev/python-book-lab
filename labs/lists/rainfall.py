days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
rain = [4, 0, 11, 7, 23, 2, 0]

wettest = 0
for position in range(1, len(rain)):
    if rain[position] > rain[wettest]:
        wettest = position

print(f"{days[wettest]} was the wettest day, with {rain[wettest]} mm.")
