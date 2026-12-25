class SavingsAccount:
    """Money that one person has saved."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        """Put money into the account."""
        self.balance += amount


anna = SavingsAccount("Anna", 50)
omar = SavingsAccount("Omar")
omar.deposit(20)

print(vars(anna))
print(vars(omar))
print(type(anna))
print(type(anna) is type(omar))
print(anna is omar)
