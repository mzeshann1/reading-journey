"""

Loading and saving the list of books as a JSON file sucht that this is the only module that touches the real data file 
so what does it means is our CLI and the GUI will never read or write the file directly they always go through these two
functions and thats why saving works the same way everywhere and its the design pattern that am gonna use and creating this
files serves that purpose 

"""


import json

DATA_FILE_NAME = "data/books.json"

"""
# func so that i could load teh books from the path in which the data is gonna be comin 
# used teh try catch as well so that i could find if something goes wrong 
"""

def load_books_from_file(file_name=DATA_FILE_NAME):
    try:
        with open(file_name, "r") as file:
            return json.load(file)

    except (FileNotFoundError, ValueError):
        return []



def save_books_to_file(list_of_books, file_name=DATA_FILE_NAME):
            
            with open(file_name, "w") as file:
                json.dump(list_of_books, file, indent=4)     


