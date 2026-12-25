"""What a library refuses, as exception classes."""


class LibraryError(Exception):
    """Anything that the library refuses."""


class NotFound(LibraryError):
    """There is no book or member with a code."""


class CodeUsed(LibraryError):
    """A code already belongs to another book or member."""


class NotAvailable(LibraryError):
    """A book cannot be lent, because it is lent already or lost."""


class NotLent(LibraryError):
    """A book was brought back that nobody had borrowed."""


class CatalogDamaged(LibraryError):
    """The saved file does not hold a catalog."""
