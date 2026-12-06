from core import storage


def test_save_and_load_books(tmp_path):
    file_name = str(tmp_path / "books.json")

    books = [
        {
            "title": "A Book",
            "author": "An Author",
            "genre": "Fiction",
            "status": "Finished",
            "rating": 4,
            "feeling": "good"
        }
    ]

    storage.save_books_to_file(books, file_name)

    loaded_books = storage.load_books_from_file(file_name)
    assert loaded_books == books


def test_save_empty_books(tmp_path):
    file_name = str(tmp_path / "empty.json")

    storage.save_books_to_file([], file_name)

    assert storage.load_books_from_file(file_name) == []




def test_missing_file(tmp_path):
    file_name = str(tmp_path / "does_not_exist.json")

    books = storage.load_books_from_file(file_name)
    assert books == []





def test_broken_json_file(tmp_path):
    file_name = str(tmp_path / "broken.json")
    with open(file_name, "w") as file:
        file.write("this is not valid json {{{")
    assert storage.load_books_from_file(file_name) == []