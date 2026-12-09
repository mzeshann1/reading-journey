import tkinter
from tkinter import messagebox

from core import books
from core import storage
from core import validation

# adding the globall variables along with keeping them intially empty or null 
    list_of_books = []
    title_entry = None
    author_entry = None
    genre_choice = None
    status_choice = None
    rating_entry = None
    feeling_entry = None
    search_entry = None
    bookslistbox = None


def format_book_line(book, book_number):
    text = f"{book_number}. {
                                book['title']} by {book['author']
                            }"
    return text + f" [{book['status']}, rating {book['rating']}]"


def books_as_text(list_to_show):
    
    if len(list_to_show) == 0:
        return "No books to show."
    
    lines = []
    book_number = 1


    for book in list_to_show:
        lines.append(
                format_book_line(book, book_number)
            )
        book_number = book_number + 1
    
    return "\n".join(lines)

def show_books_in_listbox(list_to_show):

        books_listbox.delete(0, tkinter.END)
    
        book_number = 1

        for book in list_to_show:
            books_listbox.insert(tkinter.END, format_book_line(book, book_number))
            book_number = book_number + 1

def get_selected_book_number():

    selected = books_listbox.curselection()

        if len(selected) == 0:
            return 0

        return selected[0] + 1