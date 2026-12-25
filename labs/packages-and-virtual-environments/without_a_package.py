prices = [["apples", 2.4, 12], ["pears", 3.15, 7], ["plums", 10, 140]]

print(f"{'fruit':<8}{'price':>7}{'left':>6}")
for fruit, price, left in prices:
    print(f"{fruit:<8}{price:>7.2f}{left:>6}")
