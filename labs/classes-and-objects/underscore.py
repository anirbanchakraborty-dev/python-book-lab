class SavingsAccount:
    """Money that one person has saved."""

    def __init__(self, owner):
        self.owner = owner
        self._history = []

    def deposit(self, amount):
        """Put money into the account."""
        self._history.append(amount)

    def balance(self):
        """Return the money in the account."""
        return sum(self._history)


anna = SavingsAccount("Anna")
anna.deposit(50)
anna.deposit(20)
print(anna.balance())

print(anna._history)
