from book import Book
from library import Library


library = Library()

book1 = Book(1, "Python Basics", "John Smith", 2024)
book2 = Book(2, "Learning OOP", "David Miller", 2023)
book3 = Book(3, "Clean Code", "Robert Martin", 2008)

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

library.show_books()

print("\nSearching book:")
library.search_book("Python")

print("\nDeleting book:")
library.delete_book(2)

print("\nUpdated library:")
library.show_books()

library = Library()
library.load_books()

library.save_books()