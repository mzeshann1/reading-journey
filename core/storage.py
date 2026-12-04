"""

Loading and saving the list of books as a JSON file sucht that this is the only module that touches the real data file 
so what does it means is our CLI and the GUI will never read or write the file directly they always go through these two
functions and thats why saving works the same way everywhere and its the design pattern that am gonna use and creating this
files serves that purpose 

"""

import json

# The real list of books lives here. It is created the first time we save.
DATA_FILE_NAME = "data/books.json"