class SavingsAccount:
    """Money that one person has saved."""

    def __init__(self, owner):
        self.owner = owner
        self.balance = 0


def add_gift(account):
    """Add a gift of 10 to an account."""
    account.balance += 10


anna = SavingsAccount("Anna")
family = anna
add_gift(family)
print(anna.balance)
print(family is anna)
