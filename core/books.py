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


def find_books_matching_word(list_of_books, search_word):
    """
        Find books whose title or author contains the word that we are searching 
    """
    matching_books = []
    search_word = search_word.strip().lower()
    # Linear search: look at each book one by one.
    for book in list_of_books:
        title_text = book["title"].lower()
        author_text = book["author"].lower()
        if search_word in title_text or search_word in author_text:
            matching_books.append(book)
    return matching_books


def update_book_details(list_of_books, book_number, new_status,
                        new_rating, new_feeling):
    """
        Change one books status rating or feeling and this updates the data 
    """
    # book_number is the number the user sees .
    if book_number < 1 or book_number > len(list_of_books):
        return False
    if not validation.is_status_allowed(new_status):
        return False
    if not validation.is_rating_between_1_and_5(new_rating):
        return False
    # Change only these three fields - never the title or author.
    book_to_update = list_of_books[book_number - 1]
    book_to_update["status"] = new_status
    book_to_update["rating"] = int(new_rating)
    book_to_update["feeling"] = new_feeling.strip()
    return True


def remove_book(list_of_books, book_number):
    """
        Take one book out of the list and remove it completely 
    """
    # book_number is the number the user sees (starts at 1).
    if book_number < 1 or book_number > len(list_of_books):
        return False
    list_of_books.pop(book_number - 1)
    return True


def sort_books_from_highest_rating(list_of_books):
    """
        Sort books so the highest rating is first using the bubble sort 
    """
    sorted_books = list(list_of_books)
    # Bubble sort in which we pass over the list again and again and swapping neighbours
    # which are in the wrong order such that until the highest ratings reaches the top and its sorted
    # we use nested loops
    for outer_pass in range(len(sorted_books)):
        for position in range(len(sorted_books) - 1):
            this_book = sorted_books[position]
            next_book = sorted_books[position + 1]
            if this_book["rating"] < next_book["rating"]:
                # The next book is higher rated, so move it up one place.
                sorted_books[position] = next_book
                sorted_books[position + 1] = this_book
    return sorted_books



""" now will writ e the func for the count book for every status if i check """

def count_books_in_each_status(list_of_books):
    """Count how many books are in each status"""
    # Start every status at zero so all three always appear in the summary.
    counts = {"To Read": 0, "Reading": 0, "Finished": 0}
    for book in list_of_books:
        counts[book["status"]] = counts[book["status"]] + 1
    return counts


""" below is the function to check the avg count of the rating like if i ahve to check avg rating of my finshed books which i have read """

def work_out_average_rating(list_of_books):
    """Work out the average rating of Finished books only """
    total_of_ratings = 0
    number_of_finished = 0
    for book in list_of_books:
        if book["status"] == "Finished":
            total_of_ratings = total_of_ratings + book["rating"]
            number_of_finished = number_of_finished + 1
    if number_of_finished == 0:
        # No Finished books yet, so there is no average to work out.
        return 0.0
    return total_of_ratings / number_of_finished