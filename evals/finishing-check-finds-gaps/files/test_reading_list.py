from reading_list import ReadingList


def test_add_book():  # REQ-001
    books = ReadingList()
    books.add("Emma")
    assert books.books[0]["title"] == "Emma"
