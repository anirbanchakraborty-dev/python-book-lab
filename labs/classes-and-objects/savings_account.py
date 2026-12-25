class SavingsAccount:
    """Money that one person has saved."""

    def __init__(self, owner):
        self.owner = owner
        self.balance = 0

    def deposit(self, amount):
        """Put money into the account."""
        if amount <= 0:
            raise ValueError("a deposit must be above zero")
        self.balance += amount

    def withdraw(self, amount):
        """Take money out, but never more than there is."""
        if amount <= 0:
            raise ValueError("a withdrawal must be above zero")
        if amount > self.balance:
            raise ValueError(f"there is only {self.balance} in the account")
        self.balance -= amount


anna = SavingsAccount("Anna")
print(anna.owner, anna.balance)

anna.deposit(80)
anna.withdraw(30)
print(anna.owner, anna.balance)

try:
    anna.withdraw(500)
except ValueError as error:
    print("Refused:", error)
print(anna.owner, anna.balance)
