"""Splits a bill evenly, in cents, among the guests who ate."""

from tables import show


def split(bill, guests):
    if guests == 0:
        return "refused"
    share = bill // guests
    left_over = bill % guests
    amounts = []
    for guest in range(guests):
        if left_over > 0:
            amounts.append(share + 1)
            left_over = left_over - 1
        else:
            amounts.append(share)
    assert sum(amounts) == bill
    return ", ".join(str(amount) for amount in amounts)


bills = [(4500, 3), (4000, 3), (5000, 3), (4000, 1), (2, 3), (0, 3), (4000, 0), (1000000, 7)]
show(
    ["Bill", "Guests who ate", "Amounts"],
    [(bill, guests, split(bill, guests)) for bill, guests in bills],
)
