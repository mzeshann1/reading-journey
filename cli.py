from core import books
from core import storage
from core import validation


def print_menu():
    print()
    print("-- Reading Journey --")
    print("1. Add a book")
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