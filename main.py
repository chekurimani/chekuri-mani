
from tabulate import tabulate

from inventory.errors import (
    InventoryError,
    BookNotFoundError,
    DuplicateBookError,
    InvalidPriceError
)

from inventory.storage import load_books, save_books

from inventory.services import (
    list_books,
    get_book,
    search_books,
    add_book,
    price_stats,
    group_by_genre
)


def main() -> None:
    """Run the Books Inventory Manager application."""

    books = load_books()

    while True:
        print("\n========== BOOKS INVENTORY MANAGER ==========")
        print("1. List books")
        print("2. Get book by ID")
        print("3. Search by title")
        print("4. Add a book")
        print("5. Price statistics")
        print("6. Group by genre")
        print("7. Save to file")
        print("8. Exit")

        try:
            choice = int(input("\nEnter your choice: "))

            if choice == 1:
                result = list_books(books)

                if result:
                    rows = [
                        [
                            book["id"],
                            book["title"],
                            book["author"],
                            book["genre"],
                            book["price"],
                            book["in_stock"]
                        ]
                        for book in result
                    ]

                    print(tabulate(
                        rows,
                        headers=[
                            "ID", "Title", "Author",
                            "Genre", "Price", "In Stock"
                        ],
                        tablefmt="grid"
                    ))
                else:
                    print("No books found.")

            elif choice == 2:
                book_id = int(input("Enter book ID: "))
                book = get_book(books, book_id)
                print(tabulate(
                    [[key, value] for key, value in book.items()],
                    headers=["Field", "Value"],
                    tablefmt="grid"
                ))

            elif choice == 3:
                query = input("Enter book title to search: ")
                result = search_books(books, query)

                if result:
                    for book in result:
                        print(book["id"], "-", book["title"])
                else:
                    print("No matching books found.")

            elif choice == 4:
                title = input("Enter book title: ")
                author = input("Enter author name: ")
                genre = input("Enter genre: ")
                price = float(input("Enter price: "))

                year_input = input("Enter publication year (optional): ")
                year = int(year_input) if year_input.strip() else None

                tags_input = input("Enter tags separated by commas: ")
                tags = [
                    tag.strip()
                    for tag in tags_input.split(",")
                    if tag.strip()
                ]

                book = add_book(
                    books,
                    title=title,
                    author=author,
                    genre=genre,
                    price=price,
                    year=year,
                    tags=tags
                )

                print("Book added successfully!")
                print(book)

            elif choice == 5:
                minimum, maximum, average = price_stats(books)

                print(tabulate(
                    [
                        ["Minimum price", minimum],
                        ["Maximum price", maximum],
                        ["Average price", round(average, 2)]
                    ],
                    headers=["Statistic", "Value"],
                    tablefmt="grid"
                ))

            elif choice == 6:
                grouped = group_by_genre(books)

                for genre, titles in grouped.items():
                    print(f"\n{genre}:")
                    for title in titles:
                        print(" -", title)

            elif choice == 7:
                save_books(books)

            elif choice == 8:
                print("Session ended.")
                break

            else:
                print("Please select a number between 1 and 8.")

        except BookNotFoundError as error:
            print(error)

        except DuplicateBookError as error:
            print(error)

        except InvalidPriceError as error:
            print(error)

        except InventoryError as error:
            print(error)

        except ValueError:
            print("Please enter a valid number or search value.")

        except Exception as error:
            print("Unexpected error:", error)


if __name__ == "__main__":
    main()
