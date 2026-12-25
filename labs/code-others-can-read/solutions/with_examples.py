def minutes_and_seconds(seconds: int) -> str:
    """Return a length of time as it is written beside a song.

    >>> minutes_and_seconds(185)
    '3:05'
    >>> minutes_and_seconds(59)
    '0:59'
    >>> minutes_and_seconds(0)
    '0:00'
    """
    return f"{seconds // 60}:{seconds % 60:02}"
