total = 0

for price in range(10, 50, 10):
    total = total + price
    print("Added", price)
    if total > 50:
        print("Discount on", total)

print("Total:", total)
