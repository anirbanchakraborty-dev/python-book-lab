tags = [("lamp", 35), ("chair", 60), ("rug", 48)]

total = 0
for name, price in tags:
    print(f"{name:<6}{price:>4}")
    total += price

print(f"{'total':<6}{total:>4}")
