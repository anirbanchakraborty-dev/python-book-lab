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


def carry_out(account, line):
    """Do what one typed line asks, such as "in 50" or "out 20"."""
    words = line.split()
    if len(words) != 2 or words[0] not in ("in", "out"):
        raise ValueError("type in or out and an amount, or stop")
    if not words[1].isdecimal():
        raise ValueError(f"{words[1]} is not a whole number")
    if words[0] == "in":
        account.deposit(int(words[1]))
    else:
        account.withdraw(int(words[1]))


anna = SavingsAccount("Anna")
while (line := input("What next? ")) != "stop":
    try:
        carry_out(anna, line)
        print("Balance:", anna.balance)
    except ValueError as error:
        print("Refused:", error)
print(f"{anna.owner} has {anna.balance}.")
