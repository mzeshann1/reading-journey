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


def set_entry_text(entry_box, text):
    entry_box.delete(0, tkinter.END)
    entry_box.insert(0, text)

def on_book_selected(event):
    book_number = get_selected_book_number()
    if book_number == 0:
        return
    book = list_of_books[book_number - 1]
    set_entry_text(title_entry, book["title"])
    set_entry_text(author_entry, book["author"])
    genre_choice.set(book["genre"])
    status_choice.set(book["status"])
    set_entry_text(rating_entry, str(book["rating"]))
    set_entry_text(feeling_entry, book["feeling"])

def add_button_clicked():

    added = books.add_new_book(
        list_of_books,
        title_entry.get(),
        author_entry.get(),
        genre_choice.get(),
        status_choice.get(),
        rating_entry.get(),
        feeling_entry.get()
    )

    if added:
        storage.save_books_to_file(list_of_books)
        show_books_in_listbox(list_of_books)
        messagebox.showinfo("Reading Journey", "Book added and saved.")

    else:
        messagebox.showerror(
            "Reading Journey",
            "Could not add the book. Please check the details."
        )


def update_button_clicked():

    book_number = get_selected_book_number()

    if book_number == 0:
        messagebox.showerror("Reading Journey", "Please select a book first.")
        return

        updated = books.update_book_details(
            list_of_books,
            book_number,
            status_choice.get(),
            rating_entry.get(),
            feeling_entry.get()
        )

    if updated:
        storage.save_books_to_file(list_of_books)
        show_books_in_listbox(list_of_books)

        messagebox.showinfo("Reading Journey", "Book updated and saved.")

    else:
        messagebox.showerror(
            "Reading Journey",
            "Could not update. Check the status and rating."
        )


def delete_button_clicked():

    book_number = get_selected_book_number()

    if book_number == 0:
        messagebox.showerror("Reading Journey", "Please select a book first.")
        return

    if not messagebox.askyesno("Delete book", "Are you sure?"):
        return

        books.remove_book(list_of_books, book_number)
        storage.save_books_to_file(list_of_books)
        show_books_in_listbox(list_of_books)

    messagebox.showinfo("Reading Journey", "Book deleted and saved.")


def search_button_clicked():

    found = books.find_books_matching_word(
        list_of_books,
        search_entry.get()
    )

    messagebox.showinfo("Search results", books_as_text(found))


def rank_button_clicked():

    ranked = books.sort_books_from_highest_rating(list_of_books)

    messagebox.showinfo(
        "Books ranked by rating",
        books_as_text(ranked)
    )


def summary_button_clicked():
    average = books.work_out_average_rating(list_of_books)

    message = f"To Read: {counts['To Read']}\n"
    message += f"Reading: {counts['Reading']}\n"
    message += f"Finished: {counts['Finished']}\n"
    message += f"Average rating of Finished books: {round(average, 1)}"

    messagebox.showinfo("Reading summary", message)


def show_all_button_clicked():
        show_books_in_listbox(list_of_books)

def build_window():
    global list_of_books, title_entry, author_entry, genre_choice
    global status_choice, rating_entry, feeling_entry, search_entry
    global books_listbox

    window = tkinter.Tk()
    window.title("Reading Journey")

    tkinter.Label(window, text="Title:").grid(row=0, column=0, sticky="e")
    title_entry = tkinter.Entry(window, width=30)
    title_entry.grid(row=0, column=1, columnspan=2, sticky="w")
    tkinter.Label(window, text="Author:").grid(row=1, column=0, sticky="e")
    author_entry = tkinter.Entry(window, width=30)
    author_entry.grid(row=1, column=1, columnspan=2, sticky="w")
    genre_choice = tkinter.StringVar()
    genre_choice.set(validation.ALLOWED_GENRES[0])
    tkinter.Label(window, text="Genre:").grid(row=2, column=0, sticky="e")
    menu = tkinter.OptionMenu(window, genre_choice, *validation.ALLOWED_GENRES)
    menu.grid(row=2, column=1, sticky="w")
    status_choice = tkinter.StringVar()
    status_choice.set(validation.ALLOWED_STATUSES[0])
    tkinter.Label(window, text="Status:").grid(row=3, column=0, sticky="e")
    menu = tkinter.OptionMenu(window, status_choice, *validation.ALLOWED_STATUSES)
    menu.grid(row=3, column=1, sticky="w")

    tkinter.Label(window, text="Rating (1-5):").grid(row=4, column=0, sticky="e")
    rating_entry = tkinter.Entry(window, width=10)
    rating_entry.grid(row=4, column=1, sticky="w")
    tkinter.Label(window, text="Feeling:").grid(row=5, column=0, sticky="e")
    feeling_entry = tkinter.Entry(window, width=30)
    feeling_entry.grid(row=5, column=1, columnspan=2, sticky="w")
    button = tkinter.Button(window, text="Add book", command=add_button_clicked)
    button.grid(row=6, column=0, pady=4)
    button = tkinter.Button(window, text="Update selected", command=update_button_clicked)
    button.grid(row=6, column=1, pady=4)
    button = tkinter.Button(window, text="Delete selected", command=delete_button_clicked)
    button.grid(row=6, column=2, pady=4)

    tkinter.Label(window, text="Search:").grid(row=7, column=0, sticky="e")
    search_entry = tkinter.Entry(window, width=30)
    search_entry.grid(row=7, column=1, sticky="w")
    button = tkinter.Button(window, text="Search", command=search_button_clicked)
    button.grid(row=7, column=2)
    button = tkinter.Button(window, text="Rank by rating", command=rank_button_clicked)
    button.grid(row=8, column=0, pady=4)
    button = tkinter.Button(window, text="Reading summary", command=summary_button_clicked)
    button.grid(row=8, column=1, pady=4)
    button = tkinter.Button(window, text="Show all books", command=show_all_button_clicked)
    button.grid(row=8, column=2, pady=4)
    books_listbox = tkinter.Listbox(window, width=60, height=10, exportselection=False)
    books_listbox.grid(row=9, column=0, columnspan=3, padx=5, pady=5)

    books_listbox.bind("<<ListboxSelect>>", on_book_selected)

    list_of_books = storage.load_books_from_file()
    show_books_in_listbox(list_of_books)
    return window

def main():
    window = build_window()
    window.mainloop()

if __name__ == "__main__":
    main()