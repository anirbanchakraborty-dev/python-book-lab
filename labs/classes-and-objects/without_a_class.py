def new_account(owner):
    """Return an account as a dictionary."""
    return {"owner": owner, "balance": 0}


def deposit(account, amount):
    """Put money into an account."""
    account["balance"] += amount


anna = new_account("Anna")
deposit(anna, 50)
print(anna["owner"], anna["balance"])

anna["balance"] = "a lot"
print(anna["owner"], anna["balance"])
