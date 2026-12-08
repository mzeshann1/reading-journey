from core import books
from core import storage
from core import validation


def print_menu():
    print()
    print("-- Reading Journey --")
    print("1. Add a new book")
    print("2. View all books")
    print("3. Search books")
    print("4. Update a book")
    print("5. Delete a book")
    print("6. Rank books by rating")
    print("7. Reading summary")
    print("8. Exit")



def show_all_books(list_of_books):
    if len(list_of_books) == 0:
        print("you have no books yet to show heres.")
        return
    book_number = 1
    for book in list_of_books:
        print(f"{book_number}. {book['title']} by {book['author']}")
        print(f"   Genre: {book['genre']}  |  Status: {book['status']}")
        print(f"   Rating: {book['rating']}  |  Feeling: {book['feeling']}")
        book_number = book_number + 1

def ask_for_book_number(question):
    answer = input(question).strip()
    if not answer.isdigit():
        return 0
    return int(answer)


def add_a_book(list_of_books):
        title = input("Title: ")
        author = input("Author: ")
        print("Genres: " + ", ".join(validation.ALLOWED_GENRES))
       
        genre = input("Genre: ")
        print("Statuses: " + ", ".join(validation.ALLOWED_STATUSES))
       
        status = input("Status: ")
        rating = input("Rating (1 to 5): ")

        feeling = input("Feeling (can be left empty): ")

        added = books.add_new_book(
                        list_of_books,
                        title,
                        author, 
                        genre,
                        status,
                        rating,
                        feeling
                        )

        if added:
            storage.save_books_to_file(list_of_books)
            print("Book added and saved.")
        
        else:
            print("Could not add the book. Please check the details.")


def search_for_books(list_of_books):
    search_word = input("Search word (title or author): ")
    matches = books.find_books_matching_word(list_of_books, search_word)
    
    if len(matches) == 0:
        print("No books matched your search.")
        return
    
    print("Matching books:")
    
    show_all_books(matches)


def update_a_book(list_of_books):
    show_all_books(list_of_books)

    if len(list_of_books) == 0:
        return
    
    book_number = ask_for_book_number("Number of the book to update: ")
    
    print("Statuses: " + ", ".join(validation.ALLOWED_STATUSES))
    
    new_status = input("New status: ")
    new_rating = input("New rating (1 to 5): ")
    new_feeling = input("New feeling (can be left empty): ")
    
    updated = books.update_book_details(
        list_of_books, book_number, 
        new_status, new_rating, new_feeling)
    
    if updated:
        storage.save_books_to_file(list_of_books)
    
        print("Book updated and saved.")
    else:
    
    
        print("Could not update Check the number status and rating.")



def delete_a_book(list_of_books):
    show_all_books(list_of_books)

    if len(list_of_books) == 0:
        return
    
    book_number = ask_for_book_number("Number of the book to delete: ")
    
    if book_number < 1 or book_number > len(list_of_books):
        print("That is not a valid book number.")
        return
    confirm = input("Are you sure? Type yes to delete: ").strip().lower()
    
    if confirm != "yes":
        print("Delete cancelled.")
        return
    
    books.remove_book(list_of_books, book_number)
    storage.save_books_to_file(list_of_books)
    
    print("Book deleted and saved.")




def rank_books(list_of_books):
    if len(list_of_books) == 0:
    
        print("You have no books yet.")
    
        return
    sorted_books = books.sort_books_from_highest_rating(list_of_books)

    print("Books ranked by rating (highest first):")
    
    show_all_books(sorted_books)

def show_summary(list_of_books):

    counts = books.count_books_in_each_status(list_of_books)
    average = books.work_out_average_rating(list_of_books)
    
    print("Reading summary:")
    print(f"   To Read: {counts['To Read']}")
    print(f"   Reading: {counts['Reading']}")
    print(f"   Finished: {counts['Finished']}")
    print(f"   Average rating of Finished books: {round(average, 1)}")



def main():
    list_of_books = storage.load_books_from_file()
    print("Welcome to Reading Journey!")
    keep_going = True
    while keep_going:
        print_menu()
        choice = input("Choose an option (1 to 8): ").strip()
        if choice == "1":
            add_a_book(list_of_books)
        
        elif choice == "2":
            show_all_books(list_of_books)
        
        elif choice == "3":
            search_for_books(list_of_books)
        
        elif choice == "4":
            update_a_book(list_of_books)
        
        elif choice == "5":
            delete_a_book(list_of_books)
        
        elif choice == "6":
            rank_books(list_of_books)
        
        elif choice == "7":
            show_summary(list_of_books)
        
        elif choice == "8":
            keep_going = False
            print("Goodbye!")
        
        else:
            print("Please choose a number from 1 to 8.")

if __name__ == "__main__":
    main()