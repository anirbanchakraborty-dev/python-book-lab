class SavingsAccount:
    """Money that one person has saved."""

    def __init__(self, owner):
        self.owner = owner
        self.balance = 0


anna = SavingsAccount("Anna")
anna.balence = 100
print(anna.balance)
print(vars(anna))
