"""The same counter without its lock, tried five times."""

import time
from concurrent.futures import ThreadPoolExecutor


class Counter:
    def __init__(self):
        self.value = 0

    def add(self):
        seen = self.value
        time.sleep(0.001)
        self.value = seen + 1


for _ in range(5):
    counter = Counter()
    with ThreadPoolExecutor(10) as pool:
        for _ in range(100):
            pool.submit(counter.add)
    print("100 calls give", counter.value)
