"""What can go wrong with a reading list."""


class BookError(Exception):
    """The list cannot do what it was asked."""


class BadInput(BookError):
    """What was sent does not pass the checks."""


class AlreadyThere(BookError):
    """The same book is in the list."""


class NotThere(BookError):
    """No book has this number."""
