from lib.models import (
    register_user,
    login_user,
    add_movie,
    list_movies,
    search_movies,
    delete_movie,
)
from lib.db import create_tables

create_tables()  


def register_flow():
    print("\n--- REGISTER ---")
    username = input("Enter username: ")
    password = input("Enter password: ")

    if register_user(username, password):
        print("✔ User registered successfully!")
    else:
        print("✖ Username already exists.")


def login_flow():
    print("\n--- LOGIN ---")
    username = input("Enter username: ")
    password = input("Enter password: ")

    user_id = login_user(username, password)
    if user_id:
        print("✔ Login successful!")
        return user_id
    else:
        print("✖ Invalid username or password.")
        return None


def add_movie_flow(user_id):
    print("\n--- ADD MOVIE ---")
    title = input("Movie title: ")
    year = input("Year: ")

    add_movie(user_id, title, year)
    print("✔ Movie added!")


def list_movies_flow(user_id):
    print("\n--- YOUR MOVIES ---")
    movies = list_movies(user_id)

    if not movies:
        print("No movies found.")
    else:
        for m in movies:
            print(f"{m[0]}. {m[1]} ({m[2]})")


def search_movies_flow(user_id):
    print("\n--- SEARCH MOVIES ---")
    keyword = input("Enter keyword: ")

    results = search_movies(user_id, keyword)

    if not results:
        print("No matching movies.")
    else:
        for m in results:
            print(f"{m[0]}. {m[1]} ({m[2]})")


def delete_movie_flow(user_id):
    print("\n--- DELETE MOVIE ---")
    movie_id = input("Enter movie ID to delete: ")

    delete_movie(movie_id, user_id)
    print("✔ Movie deleted (if it existed).")
