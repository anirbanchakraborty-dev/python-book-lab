class Ticket:
    """A numbered ticket for the queue at a counter."""

    next_number = 1

    def __init__(self, name):
        self.name = name
        self.number = Ticket.next_number
        Ticket.next_number += 1

    @classmethod
    def start_again(cls):
        """Give the next ticket the number 1."""
        cls.next_number = 1


for name in ["Anna", "Omar", "Mei"]:
    ticket = Ticket(name)
    print(ticket.number, ticket.name)

Ticket.start_again()
ticket = Ticket("Leo")
print(ticket.number, ticket.name)
