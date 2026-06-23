import sqlite3

def create_table():
    conn = sqlite3.connect("survey.db")
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS responses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        q1 TEXT,
        q2 TEXT,
        q3 TEXT,
        q4 TEXT,
        q5 TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_response(name, q1, q2, q3, q4, q5):
    conn = sqlite3.connect("survey.db")
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO responses
    (name, q1, q2, q3, q4, q5)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (name, q1, q2, q3, q4, q5))

    conn.commit()
    conn.close()


def get_all_responses():
    conn = sqlite3.connect("survey.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM responses")
    data = cursor.fetchall()

    conn.close()
    return data