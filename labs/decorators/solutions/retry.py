"""A decorator that calls a function again when it fails."""

from functools import wraps


def retry(times, error_kind):
    """Try up to this many times. The last error is not caught."""

    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times):
                try:
                    return function(*args, **kwargs)
                except error_kind as error:
                    print(f"  try {attempt} failed: {error}")
            return function(*args, **kwargs)

        return wrapper

    return decorator


def make_door(stuck):
    """Return a door that does not open the first few times."""
    pushes = 0

    @retry(times=3, error_kind=OSError)
    def open_door():
        nonlocal pushes
        pushes += 1
        if pushes <= stuck:
            raise OSError(f"push {pushes}, the door is stuck")
        return f"open after push {pushes}"

    return open_door


for stuck in [0, 2, 3]:
    print(f"stuck {stuck} times")
    try:
        print(" ", make_door(stuck)())
    except OSError as error:
        print("  given up:", error)
