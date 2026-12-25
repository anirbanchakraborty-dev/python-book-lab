"""Leaves nonlocal out, so last belongs to the inner function."""


def ticket_machine():
    last = 0

    def next_ticket():
        last += 1
        return last

    return next_ticket


bakery = ticket_machine()
print("bakery:", bakery())
