
from inventory.errors import (
    BookNotFoundError,
    DuplicateBookError,
    InvalidPriceError
)


def list_books(
    books: list[dict],
    genre: str | None = None,
    in_stock_only: bool = False,
    skip: int = 0,
    limit: int = 5
) -> list[dict]:
    """List books with optional filters and pagination."""

    result = [
        book for book in books
        if (genre is None or book.get("genre") == genre)
        and (not in_stock_only or book.get("in_stock", False))
    ]

    return result[skip:skip + limit]


def get_book(books: list[dict], book_id: int) -> dict:
    """Find a book using its ID."""

    for book in books:
        if book["id"] == book_id:
            return book

    raise BookNotFoundError(f"Book {book_id} not found.")


def search_books(books: list[dict], query: str) -> list[dict]:
    """Search books by title without case sensitivity."""

    if len(query.strip()) < 2:
        raise ValueError("Search query must contain at least 2 characters.")

    result = [
        book for book in books
        if query.lower() in book["title"].lower()
    ]

    return result


def add_book(
    books: list[dict],
    *,
    title: str,
    author: str,
    genre: str,
    price: float,
    year: int | None = None,
    tags: list[str] | None = None
) -> dict:
    """Add a new book to the inventory."""

    if price <= 0:
        raise InvalidPriceError("Price must be greater than zero.")

    for book in books:
        if (
            book["title"].lower() == title.lower()
            and book["author"].lower() == author.lower()
        ):
            raise DuplicateBookError("This book already exists.")

    new_id = max((book["id"] for book in books), default=0) + 1

    new_book = {
        "id": new_id,
        "title": title,
        "author": author,
        "genre": genre,
        "price": price,
        "year": year,
        "tags": tags if tags is not None else [],
        "discount": None,
        "in_stock": True
    }

    books.append(new_book)

    return new_book


def final_price(price: float, discount: float | None = None) -> float:
    """Calculate the final price after discount."""

    if price <= 0:
        raise InvalidPriceError("Price must be greater than zero.")

    if discount is not None:
        if discount < 0 or discount > 100:
            raise InvalidPriceError("Discount must be between 0 and 100.")

        price = price - (price * discount / 100)

    return round(price, 2)


def price_stats(books: list[dict]) -> tuple[float, float, float]:
    """Calculate minimum, maximum and average book prices."""

    if not books:
        return (0.0, 0.0, 0.0)

    prices = [float(book["price"]) for book in books]

    minimum = min(prices)
    maximum = max(prices)
    average = sum(prices) / len(prices)

    return (minimum, maximum, average)


def group_by_genre(books: list[dict]) -> dict[str, list[str]]:
    """Group book titles by genre."""

    grouped: dict[str, list[str]] = {}

    for book in books:
        genre = book.get("genre", "Unknown")

        if genre not in grouped:
            grouped[genre] = []

        grouped[genre].append(book["title"])

    return grouped


def unique_genres(books: list[dict]) -> list[str]:
    """Return a sorted list of unique genres."""

    genres = {book["genre"] for book in books}

    return sorted(genres)
