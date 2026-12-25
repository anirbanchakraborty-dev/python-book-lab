start = 1000
money = start
years = 0

while money < 2 * start:
    money = money * 1.05
    years += 1

print(f"{years} years, {money:.2f}")
