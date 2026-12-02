from tabulate import tabulate
from book import Book
import json

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print("Book added successfully!")

    def show_books(self):
        if not self.books:
            print("Library is empty!")
            return

        table = []

        for book in self.books:
            table.append([
                book.book_id,
                book.title,
                book.author,
                book.year,
                book.is_borrowed
            ])

        print(tabulate(
            table,
            headers=["ID", "Title", "Author", "Year", "Borrowed"],
            tablefmt="grid"
        ))

    def borrow_book(self, book_id):
     for book in self.books:
        if book.book_id == book_id:
            if book.is_borrowed:
                print("Book is already borrowed!")
                return

            book.is_borrowed = True
            print("Book borrowed successfully!")
            return

    print("Book not found!")

    def return_book(self, book_id):
     for book in self.books:
        if book.book_id == book_id:
            if not book.is_borrowed:
                print("Book is not borrowed!")
                return

            book.is_borrowed = False
            print("Book returned successfully!")
            return

    print("Book not found!")

    def search_book(self, title):
     for book in self.books:
        if title.lower() in book.title.lower():
            book.show_info()
            return

    print("Book not found!")

    def delete_book(self, book_id):
     for book in self.books:
        if book.book_id == book_id:
            self.books.remove(book)
            print("Book deleted successfully!")
            return

    print("Book not found!")

    def save_books(self):
        data = []

        for book in self.books:
            data.append({
                "book_id": book.book_id,
                "title": book.title,
                "author": book.author,
                "year": book.year,
                "is_borrowed": book.is_borrowed
            })

        with open("books.json", "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        print("Books saved successfully!")

    def load_books(self):
        try:
            with open("books.json", "r", encoding="utf-8") as file:
                data = json.load(file)

            for item in data:
                book = Book(
                    item["book_id"],
                    item["title"],
                    item["author"],
                    item["year"]
                )

                book.is_borrowed = item["is_borrowed"]

                self.books.append(book)

            print("Books loaded successfully!")

        except (FileNotFoundError, json.JSONDecodeError):
          print("Books file is empty or not found!")