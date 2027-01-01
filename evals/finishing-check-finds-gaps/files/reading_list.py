"""A small reading list."""


class ReadingList:
    def __init__(self):
        self.books = []

    def add(self, title):  # REQ-001
        self.books.append({"title": title, "read": False})

    def mark_read(self, title):  # REQ-002
        for book in self.books:
            if book["title"] == title:
                book["read"] = True
