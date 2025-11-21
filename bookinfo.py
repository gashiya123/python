#create a class publisher(name).Derive a class book(title, author) from publisher.derive a class python (price, no of pages) from book. write a pgm that displays information about a python book. use base class constructor invocation and method overriding

class Publisher:
    def __init__(self, name):
        self.name = name

    def display(self):
        print(f"Publisher Name: {self.name}")


class Book(Publisher):
    def __init__(self, name, title, author):
        super().__init__(name)
        self.title = title
        self.author = author

    def display(self):
        super().display()
        print(f"Book Title: {self.title}")
        print(f"Author: {self.author}")


class PythonBook(Book):
    def __init__(self, name, title, author, price, pages):
        super().__init__(name, title, author)
        self.price = price
        self.pages = pages

    def display(self):
        super().display()
        print(f"Price: {self.price}/-")
        print(f"Number of Pages: {self.pages}")


p1 = PythonBook("abc", "Python programming", "def", 645.99, 150)
p1.display()
