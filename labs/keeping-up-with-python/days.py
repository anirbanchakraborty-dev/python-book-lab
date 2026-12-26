"""Turns a count of seconds into a day."""

from datetime import datetime


def day_of(seconds):
    """Return the day, in UTC, that the seconds since 1970 reach."""
    return datetime.utcfromtimestamp(seconds).date()
