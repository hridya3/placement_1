
class BookNotAvailableError(Exception):
    pass

class BookNotBorrowedError(Exception):
    pass


class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False


class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed = []

    def borrow_book(self, book, library):
        if book.is_borrowed:
            raise BookNotAvailableError(book.title + " is not available")
        else:
            book.is_borrowed = True
            self.borrowed.append(book)
            print(self.name + " borrowed " + book.title)

    def return_book(self, book, library):
        if book not in self.borrowed:
            raise BookNotBorrowedError(self.name + " did not borrow " + book.title)
        else:
            book.is_borrowed = False
            self.borrowed.remove(book)
            print(self.name + " returned " + book.title)


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def show_available(self):
        print("Available books:")
        for b in self.books:
            if not b.is_borrowed:
                print("-", b.title, "by", b.author)

    def show_borrowed(self):
        print("Borrowed books:")
        for b in self.books:
            if b.is_borrowed:
                print("-", b.title, "by", b.author)



lib = Library()

b1 = Book("1984", "George ")
b2 = Book("The Hobbit", "J.R.R")

lib.add_book(b1)
lib.add_book(b2)

m1 = Member("Adwith")
m2 = Member("Raj")


m1.borrow_book(b1, lib)
try:
    m2.borrow_book(b1, lib)
except Exception as e:
    print(e)


m1.return_book(b1, lib)
try:
    m2.return_book(b2, lib)
except Exception as e:
    print(e)


lib.show_available()
lib.show_borrowed()