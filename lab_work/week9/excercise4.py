class Book:
    def __init__(self, title: str, author: str, is_available: bool = True) -> None:
        self.title = title
        self.author = author
        self.is_available = is_available

    def __str__(self) -> str:
        return f"'{self.title}' by {self.author}"


class Library:
    def __init__(self) -> None:
        self.books: list[Book] = []

    def add_book(self, book: Book) -> None:
        self.books.append(book)
        print(f"Added: {book}")

    def borrow_book(self, title: str):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.is_available:
                    book.is_available = False
                    print(f'You borrowed {book}')
                else:
                    print(f'Sorry, {book} is already checked out.')
            else:
                print(f'{book} was not found in the library.')

    def return_book(self, title: str) -> None:
        for book in self.books:
            if book.title.lower() == title.lower():
                if not book.is_available:
                    book.is_available = True
                    print(f"Thank you for returning {book}'.")
                else:
                    print(f"'{book}' was not checked out.")
                return
        print(f"Book '{title}' does not belong to this library.")

    def display_book(self, title: str):
        for book in self.books:
            if book.title.lower() == title.lower():
                print(book)
                return
        print(f'{book} was not found in the library.')

library = Library()

# 1. Add books
library.add_book(Book("1984", "George Orwell"))
library.add_book(Book("Dune", "Frank Herbert"))

# 2. Display a book's details
library.display_book("1984")
# Output: '1984' by George Orwell (Available)

# 3. Borrow a book
library.borrow_book("1984")
# Output: You borrowed '1984'.

# 4. Return a book
library.return_book("1984")
# Output: Thank you for returning '1984'.
