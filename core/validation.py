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

