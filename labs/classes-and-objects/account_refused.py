class SavingsAccount:
    """Money that one person has saved."""

    def __init__(self, owner):
        self.owner = owner
        self.balance = 0

    def withdraw(self, amount):
        """Take money out, but never more than there is."""
        if amount > self.balance:
            raise ValueError(f"there is only {self.balance} in the account")
        self.balance -= amount


anna = SavingsAccount("Anna")
anna.withdraw(30)
