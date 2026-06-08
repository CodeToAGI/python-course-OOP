"""
CodeToAGI Episode 14 Challenge
Library Book Tracker using OOP
"""

class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.available = True

    def checkout(self):
        if self.available:
            self.available = False
            print(f"'{self.title}' checked out successfully.")
        else:
            print(f"'{self.title}' is already checked out.")

    def return_book(self):
        if not self.available:
            self.available = True
            print(f"'{self.title}' returned successfully.")
        else:
            print(f"'{self.title}' is already available.")

    def book_info(self):
        status = "Available" if self.available else "Checked Out"
        return (
            f"Title: {self.title}\n"
            f"Author: {self.author}\n"
            f"Year: {self.year}\n"
            f"Status: {status}"
        )


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Added: {book.title}")

    def search_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def list_available_books(self):
        print("\n===== AVAILABLE BOOKS =====")

        available_books = [book for book in self.books if book.available]

        if not available_books:
            print("No books available.")
            return

        for index, book in enumerate(available_books, start=1):
            print(f"\nBook {index}")
            print(book.book_info())


# =====================================
# Testing the Library System
# =====================================

library = Library("CodeToAGI Library")

book1 = Book("Python Basics", "Mahaz Abbasi", 2025)
book2 = Book("Clean Code", "Robert C. Martin", 2008)
book3 = Book("Atomic Habits", "James Clear", 2018)
book4 = Book("Deep Learning", "Ian Goodfellow", 2016)
book5 = Book("AI Engineering", "Andrew Ng", 2025)

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)
library.add_book(book4)
library.add_book(book5)

print("\n")

# Checkout two books
book1.checkout()
book3.checkout()

print("\n")

# Return one book
book1.return_book()

print("\n")

# Search for a book
search_title = "Clean Code"
found_book = library.search_book(search_title)

if found_book:
    print("===== SEARCH RESULT =====")
    print(found_book.book_info())
else:
    print(f"Book '{search_title}' not found.")

print("\n")

# List all available books
library.list_available_books()
