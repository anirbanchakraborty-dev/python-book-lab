class SavingsAccount:
    """Money that one person has saved."""

    def __init__(self, owner):
        self.owner = owner
        self.balance = 0

    def deposit(self, amount):
        """Put money into the account."""
        self.balance += amount


anna = SavingsAccount("Anna")
anna.deposit(50)
print(anna.balance)

SavingsAccount.deposit(anna, 50)
print(anna.balance)
