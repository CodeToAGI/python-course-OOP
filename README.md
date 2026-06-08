# CodeToAGI Episode 14 — Object-Oriented Programming (OOP)

Welcome to Episode 14 of the CodeToAGI Python Series.

In this episode we learn the foundations of Object-Oriented Programming (OOP) in Python.

## Topics Covered

- Classes
- Objects
- Constructors (`__init__`)
- The `self` Keyword
- Attributes
- Methods
- Encapsulation
- Inheritance
- Real-world OOP Design

---

# Mini Project

Student Grade Tracker

Features:

- Add student grades
- Calculate averages
- Generate letter grades
- Produce student reports

---

# Challenge Project

Library Book Tracker

Requirements:

1. Create a `Book` class
2. Store:
   - Title
   - Author
   - Year
   - Availability Status
3. Create methods:
   - checkout()
   - return_book()
   - book_info()
4. Create a `Library` class
5. Add methods:
   - add_book()
   - search_book()
   - list_available_books()

---

# Complete Challenge Solution

```python
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.available = True

    def checkout(self):
        if self.available:
            self.available = False
            print(f"{self.title} has been checked out.")
        else:
            print(f"{self.title} is already checked out.")

    def return_book(self):
        self.available = True
        print(f"{self.title} has been returned.")

    def book_info(self):
        status = "Available" if self.available else "Checked Out"
        return f"{self.title} | {self.author} | {self.year} | {status}"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def search_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def list_available_books(self):
        print("\nAvailable Books:\n")

        found = False

        for book in self.books:
            if book.available:
                print(book.book_info())
                found = True

        if not found:
            print("No books available.")


# --------------------
# Testing
# --------------------

library = Library()

book1 = Book("Python Basics", "Mahaz Abbasi", 2025)
book2 = Book("Deep Learning", "Ian Goodfellow", 2016)
book3 = Book("Clean Code", "Robert C. Martin", 2008)
book4 = Book("Atomic Habits", "James Clear", 2018)
book5 = Book("AI Engineering", "Andrew Ng", 2025)

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)
library.add_book(book4)
library.add_book(book5)

book1.checkout()
book3.checkout()

book1.return_book()

library.list_available_books()
```

---

# Learning Outcome

By completing this challenge you will understand:

- Object Creation
- Class Design
- Method Creation
- State Management
- Encapsulation
- Real-world OOP Structure

---

# Episode Roadmap

✅ Episode 10 — Tuples & Sets

✅ Episode 11 — File Handling

✅ Episode 12 — Exception Handling

✅ Episode 13 — Modules & Libraries

✅ Episode 14 — Object-Oriented Programming

🔜 Episode 15 — Dunder Methods & Properties

---

Subscribe to the YouTube channel and continue your journey from Python to AGI.

#CodeToAGI
