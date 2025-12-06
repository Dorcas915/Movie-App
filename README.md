## Movie App — CLI Edition

A clean and easy-to-use Command Line Movie Manager built with Python & SQLite.
This project lets users register, log in, and manage their personal movie list .

## Features

# User Authentication
• Register a new account
• Log in securely

# Movie Management
• Add movies (title + year)
• List your movies
• Search movies
• Delete movies

# Database
• SQLite (movie.db) —

## Technologies Used

Python 3

SQLite3

## How It Works
main.py

Starts the app and opens the CLI.

# cli.py

Contains the interactive menu.

# helpers.py

Functions used by the menu (register, login, add movie, etc.)

# db.py

Handles database connection & table creation.

# models/user.py

User model → create, authenticate, fetch users.

# models/movie.py

Movie model → create, list, search, delete movies.



## Author

Dorcas Chepkoech