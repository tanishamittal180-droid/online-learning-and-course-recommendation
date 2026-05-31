from utils.db import conn

cursor = conn.cursor()

cursor.execute("PRAGMA table_info(progress)")
columns = cursor.fetchall()

for col in columns:
    print(col)