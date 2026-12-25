def ask_amount():
    """Ask until the answer is a whole number, and return it."""
    answer = input("Amount: ")
    while not answer.isdecimal():
        print("Please type a whole number.")
        answer = input("Amount: ")
    return int(answer)


def deposit(balance, amount):
    """Return the balance after money is paid in."""
    return balance + amount


def withdraw(balance, amount):
    """Return the balance after money is taken out, if there is enough."""
    if amount > balance:
        print("There is not enough money.")
        return balance
    return balance - amount


balance = 0
while (action := input("in, out or stop: ")) != "stop":
    if action == "in":
        balance = deposit(balance, ask_amount())
    elif action == "out":
        balance = withdraw(balance, ask_amount())
    else:
        print("Please type in, out or stop.")
    print("Balance:", balance)
