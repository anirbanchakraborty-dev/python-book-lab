"""A counter that many threads may use at once."""

import time
from concurrent.futures import ThreadPoolExecutor
from threading import Lock


class Counter:
    def __init__(self):
        self.value = 0
        self.lock = Lock()

    def add(self):
        with self.lock:
            seen = self.value
            time.sleep(0.001)  # makes a missing lock easy to see
            self.value = seen + 1


counter = Counter()
with ThreadPoolExecutor(10) as pool:
    for _ in range(100):
        pool.submit(counter.add)
print("100 calls in 10 threads give", counter.value)
