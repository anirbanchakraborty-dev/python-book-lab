class SavingsAccount:
    """Money that one person has saved."""

    interest = 2

    def __init__(self, owner):
        self.owner = owner
        self.balance = 100

    def add_interest(self):
        """Add a year of interest."""
        self.balance += self.balance * self.interest / 100


anna = SavingsAccount("Anna")
omar = SavingsAccount("Omar")
print(anna.interest, omar.interest)

SavingsAccount.interest = 3
print(anna.interest, omar.interest)

omar.interest = 5
print(anna.interest, omar.interest)
print(vars(anna))
print(vars(omar))

anna.add_interest()
omar.add_interest()
print(anna.balance, omar.balance)
