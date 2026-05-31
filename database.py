import sqlite3

def connect_db():
    conn = sqlite3.connect("learning.db", check_same_thread=False)
    return conn

conn = connect_db()
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
id INTEGER PRIMARY KEY AUTOINCREMENT,
name TEXT,
email TEXT UNIQUE,
password TEXT,
skills TEXT,
interests TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS courses(
id INTEGER PRIMARY KEY AUTOINCREMENT,
title TEXT,
category TEXT,
skills TEXT,
description TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS enrollments(
id INTEGER PRIMARY KEY AUTOINCREMENT,
user_email TEXT,
course_id INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS progress(
id INTEGER PRIMARY KEY AUTOINCREMENT,
user_email TEXT,
course_id INTEGER,
completion INTEGER
)
""")

conn.commit()