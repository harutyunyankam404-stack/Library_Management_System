class Book:
    def __init__(self,book_id,title,author,year):
        self.book_id = book_id
        self.title = title
        self.author = author 
        self.year = year
        self.is_borrowed = False

    def show_info(self):
        print(f"ID: {self.book_id}")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Year: {self.year}")
        print(f"Borrowed: {self.is_borrowed}")