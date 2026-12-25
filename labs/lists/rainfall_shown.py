rain = [4, 0, 11, 7, 23, 2, 0]

wettest = 0
print("start: wettest", wettest)
for position in range(1, len(rain)):
    if rain[position] > rain[wettest]:
        wettest = position
    print("position", position, "rain", rain[position], "wettest", wettest)
