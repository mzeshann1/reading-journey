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

