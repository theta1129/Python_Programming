import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "games.db")

def init_db():
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS games (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                wordName TEXT NOT NULL,
                category TEXT,
                firstLetter TEXT,
                words INT,
                wl INT,
                tryCount INT
            )
        """)

    except sqlite3.Error as e:
        print("DB Error:", e)
        raise
 
    finally:
        if conn is not None:
            conn.close()


def save_game(rows):
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("INSERT INTO games (wordName, category, firstLetter, words, wl, tryCount) VALUES (?, ?, ?, ?, ?, ?)", rows)
        conn.commit()

    except sqlite3.Error as e:
        print("DB Error:", e)
        if conn is not None:
            conn.rollback()
        raise

    finally:
        if conn is not None:
            conn.close()

def load_games():
    conn = None
    try:
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute("SELECT * FROM games")
        return cur.fetchall()
    except sqlite3.Error as e:
        print("DB Error:", e)
        raise
    finally:
        if conn is not None:
            conn.close()