"""Holds one function of the package."""

print("words.py runs, and its name is", __name__)


def greeting(name: str) -> str:
    """Return a greeting."""
    return f"Good morning, {name}."
