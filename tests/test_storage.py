"""

Tests for core/storage.py for saving and loading books
These tests use pytest's tmp_path, which gives each test its own temporary
folder. That way the real data/books.json which will get created  file is never read or changed so

"""

from core import storage


def test_save_then_load_returns_same_books(tmp_path):
    """
        test to check that normally saving books and loading them back gives the same list
    """
    file_name = str(tmp_path / "books.json")
    list_of_books = [{"title": "A Book", "author": "An Author",
                      "genre": "Fiction", "status": "Finished",
                      "rating": 4, "feeling": "good"}]
    storage.save_books_to_file(list_of_books, file_name)
    loaded_books = storage.load_books_from_file(file_name)
    assert loaded_books == list_of_books