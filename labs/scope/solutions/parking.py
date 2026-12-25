RATE = 3
MOST = 20


def parking_fee(hours):
    """Return the fee for some hours, never more than the most for a day."""
    fee = hours * RATE
    if fee > MOST:
        fee = MOST
    return fee


for hours in range(2, 11, 4):
    print(hours, "hours:", parking_fee(hours))
