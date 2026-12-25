class SavingsAccount:
    """Money that one person has saved."""

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance


anna = SavingsAccount("Anna", 50)
omar = SavingsAccount("Omar")
omar.balance += 20

print(vars(anna))
print(vars(omar))
print(type(anna))
print(type(anna) is type(omar))
print(anna is omar)
