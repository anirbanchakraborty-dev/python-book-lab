price = 240
saved = 0
weeks = 0

print("| Weeks | Saved | Is `saved < price`? |")
print("| --- | --- | --- |")
print(f"| {weeks} | {saved} | {saved < price} |")
while saved < price:
    saved = saved + 35
    weeks = weeks + 1
    print(f"| {weeks} | {saved} | {saved < price} |")
