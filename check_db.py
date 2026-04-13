import sqlite3

conn = sqlite3.connect("phishing.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM user_activity")
rows = cursor.fetchall()

for row in rows:
    print(row)

conn.close()