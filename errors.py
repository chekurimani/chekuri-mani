class InventoryError(Exception):
    """Base exception for inventory errors."""


class BookNotFoundError(InventoryError):
    """Raised when a book is not found."""


class DuplicateBookError(InventoryError):
    """Raised when a duplicate book is added."""


class InvalidPriceError(InventoryError):
    """Raised when the book price is invalid."""