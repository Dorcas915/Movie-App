from lib.db import get_connection


def register_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        return True
    except:
        return False
    finally:
        conn.close()


def login_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM users WHERE username = ? AND password = ?", (username, password))
    user = cursor.fetchone()

    conn.close()
    return user[0] if user else None



def add_movie(user_id, title, year):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO movies (user_id, title, year) VALUES (?, ?, ?)", (user_id, title, year))
    conn.commit()
    conn.close()


def list_movies(user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, title, year FROM movies WHERE user_id = ?", (user_id,))
    movies = cursor.fetchall()

    conn.close()
    return movies


def search_movies(user_id, keyword):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, title, year FROM movies WHERE user_id = ? AND title LIKE ?", (user_id, f"%{keyword}%"))
    results = cursor.fetchall()

    conn.close()
    return results


def delete_movie(movie_id, user_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM movies WHERE id = ? AND user_id = ?", (movie_id, user_id))
    conn.commit()
    conn.close()
