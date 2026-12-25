"""Works out the change for a price and the money that was paid."""

for price, paid in [(7, 10), (10, 10), (12, 10), (0, 10), (7, 1000000)]:
    if paid < price:
        print("price", price, "paid", paid, "refused,", price - paid, "is missing")
    else:
        print("price", price, "paid", paid, "change", paid - price)
