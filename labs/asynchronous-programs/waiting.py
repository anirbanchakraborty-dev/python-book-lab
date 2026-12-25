"""Draws who waits when. One sign stands for a fifth of a second."""

import time

SECONDS = {"news": 0.6, "weather": 0.2, "map": 0.8, "photo": 0.4, "song": 1.0}


class Chart:
    """Remember when each job started and ended."""

    def __init__(self):
        self.start = time.perf_counter()
        self.begins = {}
        self.ends = {}

    def now(self):
        return round((time.perf_counter() - self.start) / 0.2)

    def begin(self, name):
        self.begins[name] = self.now()

    def end(self, name):
        self.ends[name] = self.now()

    def draw(self):
        for name, begin in self.begins.items():
            end = self.ends[name]
            print(f"{name:8}|" + " " * begin + "#" * (end - begin))
        print(f"all done after {max(self.ends.values()) / 5:.1f} seconds")
