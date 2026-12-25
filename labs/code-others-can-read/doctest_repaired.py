def initials(name: str) -> str:
    """Return the first letter of each part of a name.

    >>> initials("Mei Lin")
    'ML'
    >>> initials("anna berg")
    'AB'
    """
    return "".join(part[0].upper() for part in name.split())
