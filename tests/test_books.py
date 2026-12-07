
from core import books


def make_sample_books():
    sample = []
    books.add_new_book(sample, 
                            "Dune", "Frank Herbert", "Fiction",
                            "Finished", "5", "Loved it")
    books.add_new_book(sample, "Sapiens", "Yuval Noah Harari",
                       "Non-fiction", 
                       "Reading", 
                       "4", 
                       "Interesting")
    books.add_new_book(sample, "Educated", 
                            "Tara Westover",
                           "Biography", "Finished", "3", "Moving")
    return sample




def test_add_book():
    my_books = []

    result = books.add_new_book(my_books, "Dune", "Frank Herbert",
                                "Fiction", 
                                "Finished", "5", "Loved it")

    assert result is True
    assert len(my_books) == 1




def test_book_details_are_saved():
    my_books = []
    books.add_new_book(my_books, "Dune", 
                    "Frank Herbert",
                       "Fiction", "Finished", "5", "Loved it")
    book = my_books[0]
    assert book["title"] == "Dune"
    assert book["author"] == "Frank Herbert"
    assert book["rating"] == 5




def test_empty_title_is_not_accepted():
    my_books = []

    result = books.add_new_book(my_books, "", "Frank Herbert",
                                "Fiction", "Finished", "5", "Loved it")

    assert result is False
    assert my_books == []


def test_invalid_genre_is_rejected():
    my_books = []

    result = books.add_new_book(my_books, "Dune", "Frank Herbert",
                                "Horror", "Finished", "5", "Loved it")

    assert result is False
    assert len(my_books) == 0




def test_rating_above_five_is_rejected():
    my_books = []

    result = books.add_new_book(my_books, "Dune", "Frank Herbert",
                                "Fiction", "Finished", "6", "Loved it")

    assert result is False
    assert my_books == []




def test_find_book_by_title():
    my_books = make_sample_books()
    found = books.find_books_matching_word(my_books, "dune")

    assert len(found) == 1
    assert found[0]["title"] == "Dune"


def test_find_book_by_author():
    my_books = make_sample_books()
    found = books.find_books_matching_word(my_books, "Harari")
    assert len(found) == 1
    assert found[0]["title"] == "Sapiens"




def test_search_is_not_case_sensitive():
    my_books = make_sample_books()
    found = books.find_books_matching_word(my_books, "SAPIENS")

    assert len(found) == 1





def test_search_without_matching_book():
    my_books = make_sample_books()

    assert books.find_books_matching_word(my_books, "zzz") == []


def test_update_book_details():
             my_books = make_sample_books()

            result = books.update_book_details(my_books, 1, "Reading", "2",
                                            "Changed my mind")

            assert result is True
            assert my_books[0]["status"] == "Reading"
            assert my_books[0]["rating"] == 2
            assert my_books[0]["feeling"] == "Changed my mind"


def test_update_keeps_title_and_author():
    my_books = make_sample_books()

    books.update_book_details(my_books, 1, "Reading", "2", "Changed")

    assert my_books[0]["title"] == "Dune"
    assert my_books[0]["author"] == "Frank Herbert"




def test_update_with_wrong_book_number():
        my_books = make_sample_books()

        result = books.update_book_details(my_books, 99, "Reading", "2", "x")

        assert result is False


def test_update_with_invalid_rating():
    my_books = make_sample_books()

    result = books.update_book_details(my_books, 1, "Reading", "9", "x")

    assert result is False
    assert my_books[0]["rating"] == 5


def test_remove_book():
            my_books = make_sample_books()
            result = books.remove_book(my_books, 1)

            assert result is True
            assert len(my_books) == 2


def test_remove_the_correct_book():
    my_books = make_sample_books()
    books.remove_book(my_books, 1)
    assert my_books[0]["title"] == "Sapiens"


def test_remove_with_wrong_book_number():
    my_books = make_sample_books()

    result = books.remove_book(my_books, 99)

    assert result is False
    assert len(my_books) == 3






def make_unsorted_books():
    sample = []
    books.add_new_book(sample, "Low", "A", "Fiction", "Finished", "2", "")
    books.add_new_book(sample, "High", "B", "Fiction", "Finished", "5", "")
    books.add_new_book(sample, "Middle", "C", "Fiction", "Finished", "3", "")

    return sample


def test_sort_places_highest_rating_first():
    result = books.sort_books_from_highest_rating(make_unsorted_books())
    assert result[0]["title"] == "High"
    assert result[-1]["title"] == "Low"


def test_sort_orders_all_ratings():
    result = books.sort_books_from_highest_rating(make_unsorted_books())
    ratings = [book["rating"] for book in result]

    assert ratings == [5, 3, 2]




def test_sort_keeps_original_list_unchanged():
    my_books = make_unsorted_books()
    books.sort_books_from_highest_rating(my_books)
    assert my_books[0]["title"] == "Low"




def test_sort_empty_list():
    assert books.sort_books_from_highest_rating([]) == []



def test_count_books_in_each_status():
    counts = books.count_books_in_each_status(make_sample_books())
    assert counts["Finished"] == 2
    assert counts["Reading"] == 1
    assert counts["To Read"] == 0

def test_count_on_empty_list_is_all_zeros():
    counts = books.count_books_in_each_status([])
    assert counts == {"To Read": 0, "Reading": 0, "Finished": 0}



def test_average_uses_only_finished_books():

    average = books.work_out_average_rating(make_sample_books())

    assert average == 4.0


def test_average_with_no_finished_books_is_zero():
    
    list_of_books = []
    
    books.add_new_book(
        list_of_books, 
        "Later", 
        "X", 
        "Fiction", 
        "To Read", 
        "5",
        "")
    average = books.work_out_average_rating(list_of_books)
    assert average == 0.0