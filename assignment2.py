class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(book, "added")

    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(book, "removed")
        else:
            print("Book not found")

    def display(self):
        print("Available Books:", self.books)


lib = Library()

lib.add_book("Python")
lib.add_book("Java")
lib.remove_book("Java")
lib.display()