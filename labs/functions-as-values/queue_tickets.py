"""Changes a remembered name with nonlocal."""


def ticket_machine():
    last = 0

    def next_ticket():
        nonlocal last
        last += 1
        return last

    return next_ticket


bakery = ticket_machine()
bank = ticket_machine()
print("bakery:", bakery(), bakery(), bakery())
print("bank:", bank())
print("bakery:", bakery())
