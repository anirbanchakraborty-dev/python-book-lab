class SavingsAccount:
    """Money that one person has saved."""

    def __init__(self, owner):
        self.owner = owner
        self.balance = 0

    def deposit(amount):
        """Put money into the account."""
        self.balance += amount


anna = SavingsAccount("Anna")
anna.deposit(50)
