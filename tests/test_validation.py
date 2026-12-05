"""

writing the tests for the validations that we have implemented 
so that we can find the true result here 
each is tested with the normal boundry and teh the invalid style input

"""

from core import validation


# --- is_text_filled_in which is gonna be used for title and author ---

def test_text_with_words_is_filled_in():
    """Normal: real text counts as filled in."""
    assert validation.is_text_filled_in("The Alchemist") is True


def test_empty_text_is_not_filled_in():
    """Invalid: an empty title or author is rejected."""
    assert validation.is_text_filled_in("") is False


def test_spaces_only_text_is_not_filled_in():
    """Invalid: text that is only spaces is rejected."""
    assert validation.is_text_filled_in("   ") is False


# --- is_rating_between_1_and_5 ---

def test_rating_three_is_allowed():
    """Normal: 3 is a valid rating."""
    assert validation.is_rating_between_1_and_5("3") is True


def test_rating_one_is_allowed():
    """
        Boundary 1 is the lowest allowed rating and is withing teh range of 1 to 5
    """
    assert validation.is_rating_between_1_and_5("1") is True


def test_rating_five_is_allowed():
    """
        Boundary 5 is the highest allowed rating but in range
    """
    assert validation.is_rating_between_1_and_5("5") is True


def test_rating_zero_is_not_allowed():
    """
        Boundary 0 is just outside the allowed range
    """
    assert validation.is_rating_between_1_and_5("0") is False


def test_rating_six_is_not_allowed():
    """
        Boundary with 6 is just outside the allowed range
        we set that to 1 to 5 in validatiosn to change that we have to update that tooo
    """
    assert validation.is_rating_between_1_and_5("6") is False


def test_decimal_rating_is_not_allowed():
    """Invalid if a decimal rating like 3.5 is rejected."""
    assert validation.is_rating_between_1_and_5("3.5") is False


def test_non_numeric_rating_is_not_allowed():
    """Invalid as letters are not a rating."""
    assert validation.is_rating_between_1_and_5("abc") is False

# --- is_genre_allowed although in the dropdown but at backend we need to make it solid ---

def test_known_genre_is_allowed():
    """Normal as Fiction is an allowed genre """
    assert validation.is_genre_allowed("Fiction") is True


def test_unknown_genre_is_not_allowed():
    """Invalid a genre that is not in the list is rejected and that gives false"""
    assert validation.is_genre_allowed("Horror") is False


# --- is_status_allowed ---

def test_known_status_is_allowed():
    """Normal as Reading is an allowed status."""
    assert validation.is_status_allowed("Reading") is True


def test_unknown_status_is_not_allowed():
    """Invalida as a status that is not in the list is rejected."""
    assert validation.is_status_allowed("Done") is False