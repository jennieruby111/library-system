import json

class Book:
    def __init__(self, title, author, read=False):
        self.title = title
        self.author = author
        self.read = read

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "read": self.read
        }


class Library:
    def __init__(self):
        self.books = []
        self.load()

    def add_book(self, title, author):
        self.books.append(Book(title, author))
        self.save()

    def delete_book(self, index):
        if 0 <= index < len(self.books):
            self.books.pop(index)
            self.save()

    def show_books(self):
        return self.books

    def save(self):
        with open("books.json", "w") as f:
            json.dump([b.to_dict() for b in self.books], f, indent=4)

    def load(self):
        try:
            with open("books.json", "r") as f:
                data = json.load(f)
                for item in data:
                    self.books.append(Book(item["title"], item["author"], item["read"]))
        except:
            self.books = []