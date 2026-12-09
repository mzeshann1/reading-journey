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
    text = f"{book_number}, {
                                book['title']} by {book['author']
                            }"
    return text + f" [{book('status')}, rating {book['rating']}]"