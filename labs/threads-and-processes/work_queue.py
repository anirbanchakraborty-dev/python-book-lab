"""Three workers take jobs from one queue until it tells them to stop."""

import time
from concurrent.futures import ThreadPoolExecutor
from queue import Queue

WORKERS = 3
jobs = Queue()
done = Queue()


def worker():
    """Take jobs until None arrives, and return how many were done."""
    count = 0
    while (job := jobs.get()) is not None:
        time.sleep(0.05)
        done.put(job * job)
        count += 1
    return count


for number in range(1, 13):
    jobs.put(number)
for _ in range(WORKERS):
    jobs.put(None)  # one for each worker

with ThreadPoolExecutor(WORKERS) as pool:
    workers = [pool.submit(worker) for _ in range(WORKERS)]
print("jobs done:", sum(future.result() for future in workers))
print(sorted(done.get() for _ in range(12)))
print("left in the queue:", jobs.qsize())
