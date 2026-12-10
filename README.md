# Reading Journey

A small, beginner-friendly Python app for one person to track the books they
read, rate them, and note how each book made them feel.

It comes in two versions that share the same logic:

- a text menu (CLI), run with `python3 cli.py`
- a window (GUI), run with `python3 gui.py`

Both versions call exactly the same functions in the `core/` folder, so they
always behave the same way.

## Features

Reading Journey does eight things:

1. **Add a book** (FR1) — with validation, so only valid books are saved
2. **View all books** (FR2) — shows every book and all its details
3. **Search books** (FR3) — by title or author
4. **Update a book** (FR4) — change its status, rating or feeling
5. **Delete a book** (FR5) — with a confirmation step
6. **Rank books by rating** (FR6) — highest rated first
7. **Reading summary** (FR7) — counts per status and the average rating of finished books
8. **Save and load automatically** (FR8) — your books are stored in a JSON file

Each book has six fields: **title**, **author**, **genre**, **status**,
**rating** (a whole number from 1 to 5) and **feeling** (which may be empty).

## Project layout

```
.
├── cli.py            # text menu version
├── gui.py            # window version (Tkinter)
├── core/             # shared logic used by both versions
│   ├── books.py      # add, search, update, delete, sort, count, average
│   ├── validation.py # checks that input is allowed
│   └── storage.py    # loads and saves the JSON file
├── tests/            # pytest tests for the core functions
├── data/
│   └── sample_books.json   # example books (your real data is not kept here)
├── requirements.txt  # lists pytest
├── README.md
└── .gitignore
```

## Requirements

- **Python 3.** Tkinter comes with Python, so there is nothing extra to install
  to run the window version.

(On some computers the command is `python` instead of `python3`.)

## Install (only needed for the tests)

The apps themselves need nothing extra. The automated tests use `pytest`, which
you can install with:

```
python3 -m pip install -r requirements.txt
```

## How to run

Run the commands from the project's top folder.

Text version (CLI):

```
python3 cli.py
```

Window version (GUI):


```
python3 gui.py
```

## How to run the tests


```
python3 -m pytest
```


## Where your books are stored

Your real books are saved in `data/books.json`. This file is created the first
time you add a book. It is **not** uploaded to GitHub — it is listed in
`.gitignore`. The `data/sample_books.json` file holds a few example books for
reference only.

If the data file is ever missing or damaged, the app simply starts with an
empty list instead of crashing.


## Generative AI Acknowledgement

Generative AI (Anthropic's Claude) was used during this project as a learning assistant with whom I discussed the things and it helped me understanding the different concepts like what is git and github what are the sorting methods and helped me think like an software engineer such that I could plan and analyze and how to keep things organized and well structred so that I give the best quality in the production. I designed, wrote, ran and tested all the code myself, and I can explain every design and implementation decision.


## Submitted By
Name: Muhammad Zeeshan
ID: 26035966
Module: Foundations of Programming and 
Software Engineering 