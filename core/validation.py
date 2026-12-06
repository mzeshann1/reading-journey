


ALLOWED_GENRES = ["Fiction", "Non-fiction", "Poetry", "Biography", "Other"]

ALLOWED_STATUSES = ["To Read", "Reading", "Finished"]


def is_text_filled_in(text):
    return text.strip() != ""



def is_rating_between_1_and_5(rating_text):
    rating_text = str(rating_text).strip()

    if not rating_text.isdigit():
        return False
    
    number = int(rating_text)
    return 1 <= number <= 5


def is_genre_allowed(genre):
    return genre in ALLOWED_GENRES



def is_status_allowed(status):

    return status in ALLOWED_STATUSES