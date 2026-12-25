class Stopwatch:
    """Adds up the time between each start and stop, in seconds."""

    def __init__(self):
        self.total = 0
        self._started_at = None

    def start(self, now):
        """Start at a moment given in seconds."""
        if self._started_at is not None:
            raise ValueError("the stopwatch is already running")
        self._started_at = now

    def stop(self, now):
        """Stop at a moment given in seconds, and add the time that passed."""
        if self._started_at is None:
            raise ValueError("the stopwatch is not running")
        self.total += now - self._started_at
        self._started_at = None


watch = Stopwatch()
watch.start(10)
watch.stop(25)
watch.start(60)
watch.stop(100)
print(watch.total)

try:
    watch.stop(120)
except ValueError as error:
    print("Refused:", error)
