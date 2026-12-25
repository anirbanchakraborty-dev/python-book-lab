"""The same two threads, with a lock around the reading and the writing."""

import time
from concurrent.futures import ThreadPoolExecutor
from threading import Lock

balance = 100
lock = Lock()


def pay_in(name, amount, wait):
    global balance
    time.sleep(wait)
    with lock:
        seen = balance
        print(f"{name} reads {seen}")
        time.sleep(0.6)
        balance = seen + amount
        print(f"{name} writes {seen} + {amount} = {balance}")


with ThreadPoolExecutor() as pool:
    pool.submit(pay_in, "Anna", 30, 0)
    pool.submit(pay_in, "Omar", 50, 0.3)

print("the balance is", balance, "and should be", 100 + 30 + 50)
