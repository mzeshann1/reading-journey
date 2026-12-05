"""

checking the validation of the inputs in whic we are gonna add the data 
of our app both the cli and the gui will call this before actually saving
the the data or record so that we always get the valid values and the bad 
value is rejected before it stores

"""


# we are setting the only values allowed for genre and status here and pasing them as an array 
# with these we are actually inputing the the statuses thingss already and these can be changd later on 

ALLOWED_GENRES = ["Fiction", "Non-fiction", "Poetry", "Biography", "Other"]

ALLOWED_STATUSES = ["To Read", "Reading", "Finished"]

def is_text_filled_in(text):
    """
        True if the text has real characters not a blank insertion
    """
    return text.strip() != ""


def is_rating_between_1_and_5(rating_text):
    """
        True if the text is a whole number from 1 to 5
        currently taking the input from star 1 to 5 just like google gives in google maps 
    """
    rating_text = str(rating_text).strip()
    if not rating_text.isdigit():
        return False
    rating_number = int(rating_text)
    return 1 <= rating_number <= 5


def is_genre_allowed(genre):
    """
        True if the genre is one of the allowed genres
        these are already set above thorugh the our array at aboev 
    """
    return genre in ALLOWED_GENRES





def is_status_allowed(status):
    """
        True if the status is one of the allowed statuses
        this as well is already set abouve in the array 
    """
    return status in ALLOWED_STATUSES