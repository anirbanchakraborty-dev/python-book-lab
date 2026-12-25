class SavingsAccount:
    """Money that one person has saved."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    @classmethod
    def from_line(cls, line):
        """Make an account from a line such as "Anna,50"."""
        owner, balance = line.split(",")
        return cls(owner, int(balance))

    @staticmethod
    def is_amount(text):
        """Say whether a text is a whole number above zero."""
        return text.isdecimal() and int(text) > 0


for line in ["Anna,50", "Omar,20"]:
    account = SavingsAccount.from_line(line)
    print(account.owner, account.balance)

print(SavingsAccount.is_amount("30"))
print(SavingsAccount.is_amount("thirty"))
