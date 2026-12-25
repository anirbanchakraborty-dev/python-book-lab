"""Two threads change one value, and one change is lost."""

import time
from concurrent.futures import ThreadPoolExecutor

balance = 100


def pay_in(name, amount, wait):
    global balance
    time.sleep(wait)
    seen = balance
    print(f"{name} reads {seen}")
    time.sleep(0.6)  # long enough for the other thread to read as well
    balance = seen + amount
    print(f"{name} writes {seen} + {amount} = {balance}")


with ThreadPoolExecutor() as pool:
    pool.submit(pay_in, "Anna", 30, 0)
    pool.submit(pay_in, "Omar", 50, 0.3)

print("the balance is", balance, "and should be", 100 + 30 + 50)
