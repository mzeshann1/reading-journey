"""

Loading and saving the list of books as a JSON file sucht that this is the only module that touches the real data file 
so what does it means is our CLI and the GUI will never read or write the file directly they always go through these two
functions and thats why saving works the same way everywhere and its the design pattern that am gonna use and creating this
files serves that purpose 

"""

import json

# The real list of books lives here. It is created the first time we save.
DATA_FILE_NAME = "data/books.json"


def load_books_from_file(file_name=DATA_FILE_NAME):
    """Load the list of books from the JSON file. (FR8, NFR3)"""
    try:
        with open(file_name, "r") as data_file:
            return json.load(data_file)
    except (FileNotFoundError, ValueError):
        # No file yet, or the file is damaged: start with an empty list
        # instead of crashing. The next save will overwrite the bad file.
        return []


def save_books_to_file(list_of_books, file_name=DATA_FILE_NAME):
    """
        Save the whole list of books into the JSON file
    
    """
    with open(file_name, "w") as data_file:
        json.dump(list_of_books, data_file, indent=4)