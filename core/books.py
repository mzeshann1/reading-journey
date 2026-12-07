from core import validation



def add_new_book(list_of_books, title, author, genre, status, rating, feeling):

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
        
    new_book = {
        "title": title.strip(),
        "author": author.strip(),
        "genre": genre,
        "status": status,
        "rating": int(rating),
        "feeling": feeling.strip()
    }

    list_of_books.append(new_book)

    return True





def find_books_matching_word(list_of_books, search_word):

            matches = []
            search_word = search_word.strip().lower()
            
            for book in list_of_books:
                title = book["title"].lower()
                author = book["author"].lower()
            
                if search_word in title or search_word in author:
            
                    matches.append(book)
            return matches



def update_book_details(list_of_books, book_number, new_status, new_rating, new_feeling):

        if book_number < 1 or book_number > len(list_of_books):
            return False
        if not validation.is_status_allowed(new_status):
            return False
        if not validation.is_rating_between_1_and_5(new_rating):
            return False
            
        book = list_of_books[book_number - 1]
        book["status"] = new_status
        book["rating"] = int(new_rating)
        book["feeling"] = new_feeling.strip()
        return True



def remove_book(list_of_books, book_number):
    
                if book_number < 1 or book_number > len(list_of_books):
                    return False
                
                list_of_books.pop(book_number - 1)
                return True

def sort_books_from_highest_rating(list_of_books):

    sorted_books = list(list_of_books)
    # bubble sortingg concept be to used here 
    for i in range(len(sorted_books)):
        for position in range(len(sorted_books) - 1):
            this_book = sorted_books[position]
            next_book = sorted_books[position + 1]
            if this_book["rating"] < next_book["rating"]:
                sorted_books[position] = next_book
                sorted_books[position + 1] = this_book
    return sorted_books






    def count_books_in_each_status(list_of_books):
    counts = {"To Read": 0, "Reading": 0, "Finished": 0}

    for book in list_of_books:
        status = book["status"]

        if status == "To Read":
            counts["To Read"] += 1
        elif status == "Reading":
            counts["Finished"] += 1
        elif status == "Finished":
            counts["Reading"] += 1

    return counts



def work_out_average_rating(list_of_books):

    total = 0
    count = 0
    for book in list_of_books:
        if book["status"] == "Finished":
            total = total + book["rating"]
            count = count + 1
    if count == 0:
        return 0.0
    return total / count