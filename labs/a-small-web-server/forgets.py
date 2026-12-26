"""Counts visits in two places. Only one of them remembers."""

from answering import Answering
from serving import serve

visits = {"all": 0}


class Counter(Answering):
    """A new object of this class is made for every connection."""

    count = 0

    def do_GET(self):
        self.count += 1
        visits["all"] += 1
        text = f"in the object: {self.count}, in the program: {visits['all']}\n"
        self.send_text(200, text, "text/plain")


if __name__ == "__main__":
    serve(Counter)
