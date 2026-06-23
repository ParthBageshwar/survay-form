import sqlite3

conn = sqlite3.connect("survey.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM responses")

data = cursor.fetchall()

for row in data:
    print(row)

conn.close()