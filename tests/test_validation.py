
from core import validation



def test_valid_text():
    assert validation.is_text_filled_in("The Alchemist") is True

def test_empty_text():
    assert validation.is_text_filled_in("") is False


def test_text_with_only_spaces():
    assert validation.is_text_filled_in("   ") is False




def test_valid_rating():
    assert validation.is_rating_between_1_and_5("3") is True


def test_rating_one():
    assert validation.is_rating_between_1_and_5("1") is True


def test_rating_five():
    assert validation.is_rating_between_1_and_5("5") is True

def test_rating_zero():
    assert validation.is_rating_between_1_and_5("0") is False




def test_rating_above_five():
    assert validation.is_rating_between_1_and_5("6") is False


def test_decimal_rating():
    assert validation.is_rating_between_1_and_5("3.5") is False


def test_text_instead_of_rating():
    assert validation.is_rating_between_1_and_5("abc") is False




def test_valid_genre():
    assert validation.is_genre_allowed("Fiction") is True


def test_invalid_genre():
    assert validation.is_genre_allowed("Horror") is False


def test_valid_status():
    assert validation.is_status_allowed("Reading") is True
def test_invalid_status():
    assert validation.is_status_allowed("Done") is False
