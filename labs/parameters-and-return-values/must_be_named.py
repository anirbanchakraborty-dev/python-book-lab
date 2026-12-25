def ticket_price(age, *, member=False):
    """Return the price of a ticket. The word member must be written out."""
    price = 6 if age < 18 else 10
    if member:
        price -= 2
    return price


print(ticket_price(30))
print(ticket_price(30, member=True))
print(ticket_price(12, member=True))
