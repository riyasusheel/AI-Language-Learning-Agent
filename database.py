import sqlite3


DATABASE = "learning.db"


def create_database():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vocabulary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            word TEXT,
            meaning TEXT,
            example TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            activity TEXT,
            score INTEGER
        )
    """)

    connection.commit()
    connection.close()


def save_vocabulary(word, meaning, example):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO vocabulary (word, meaning, example) VALUES (?, ?, ?)",
        (word, meaning, example)
    )

    connection.commit()
    connection.close()


def get_vocabulary():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM vocabulary")

    data = cursor.fetchall()

    connection.close()

    return data


def save_progress(activity, score):
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO progress (activity, score) VALUES (?, ?)",
        (activity, score)
    )

    connection.commit()
    connection.close()


def get_progress():
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM progress")

    data = cursor.fetchall()

    connection.close()

    return data


create_database()