"""Times a block, and keeps the time for later."""

import time


class Timed:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, kind, error, trace):
        self.seconds = time.perf_counter() - self.start


with Timed() as tea:
    time.sleep(0.2)
print(f"the block took {tea.seconds:.2f} seconds")

try:
    with Timed() as short:
        raise ValueError("stopped early")
except ValueError as error:
    print(f"{error}, after {short.seconds:.2f} seconds")
