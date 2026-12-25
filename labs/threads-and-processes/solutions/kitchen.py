"""A cook and a waiter, with a counter that has room for two plates."""

import time
from concurrent.futures import ThreadPoolExecutor
from queue import Queue

DISHES = ["soup", "rice", "fish", "cake"]
counter = Queue(maxsize=2)


def cook():
    for dish in DISHES:
        counter.put(dish)  # waits while the counter is full
    counter.put(None)


def waiter():
    served = []
    while (dish := counter.get()) is not None:
        time.sleep(0.05)
        served.append(dish)
    return served


with ThreadPoolExecutor() as pool:
    pool.submit(cook)
    served = pool.submit(waiter).result()
print("served:", served)
print("nothing lost, and in the same order:", served == DISHES)
