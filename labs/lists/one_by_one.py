rain = [4, 0, 11, 7, 23, 2, 0]

wet_days = 0
for amount in rain:
    if amount > 0:
        wet_days += 1

print("Days with rain:", wet_days)
