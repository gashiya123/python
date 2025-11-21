# Create class Book (title, author). Add attribute 'publisher' at runtime. If the attribute 'publisher' is available in Book object, then print <title> written by <author> is published by <publisher>, else print 'Unknown Publisher'

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

title = input("Enter book title: ")
author = input("Enter author name: ")

b = Book(title, author)

publisher = input("Enter publisher (press Enter if unknown): ")

if publisher:
    b.publisher = publisher   

if hasattr(b, 'publisher'):
    print(f"{b.title} written by {b.author} is published by {b.publisher}")
else:
    print("Unknown Publisher")
