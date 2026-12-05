"""

this is the main file of the book actions which 
both the cli and the gui will share 
each function will be takig the data in and out 
so text app and window app can utilize this 

"""

from core import validation



def add_new_book(list_of_books, title, author, genre, status, rating, feeling):
    """
        Make a new book dictionary and add it to the list
    """
    # Check every field first, so an invalid book is never stored
    # checking the validation through our validation logics 
    if not validation.is_text_filled_in(title):
        return False
    if not validation.is_text_filled_in(author):
        return False
    if not validation.is_genre_allowed(genre):
        return False
    if not validation.is_status_allowed(status):
        return False
    if not validation.is_rating_between_1_and_5(rating):
        return False
    # All fields are valid, so build the book and add it to the list
    new_book = {"title": title.strip(), "author": author.strip(),
                "genre": genre, "status": status,
                "rating": int(rating), "feeling": feeling.strip()}
    list_of_books.append(new_book)
    return True