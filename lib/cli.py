from lib.helpers import (
    register_flow,
    login_flow,
    add_movie_flow,
    list_movies_flow,
    search_movies_flow,
    delete_movie_flow
)

def main():
    user_id = None

    while True:
        print("\n1. Register")
        print("2. Login")
        print("3. Add Movie")
        print("4. List My Movies")
        print("5. Search Movies")
        print("6. Delete Movie")
        print("0. Quit")

        choice = input("> ")

        if choice == "1":
            register_flow()

        elif choice == "2":
            user_id = login_flow()

        elif choice == "3":
            if user_id:
                add_movie_flow(user_id)
            else:
                print("✖ You must login first!")

        elif choice == "4":
            if user_id:
                list_movies_flow(user_id)
            else:
                print("✖ You must login first!")

        elif choice == "5":
            if user_id:
                search_movies_flow(user_id)
            else:
                print("✖ You must login first!")

        elif choice == "6":
            if user_id:
                delete_movie_flow(user_id)
            else:
                print("✖ You must login first!")

        elif choice == "0":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")
