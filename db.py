import sqlite3

conn = sqlite3.connect(
    "database/learning.db",
    check_same_thread=False
)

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
description TEXT,
image TEXT
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS enrollments(
id INTEGER PRIMARY KEY AUTOINCREMENT,
email TEXT,
course_id INTEGER
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS progress(
id INTEGER PRIMARY KEY AUTOINCREMENT,
email TEXT,
course_id INTEGER,
completion INTEGER
)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS progress(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT,
    course_id INTEGER,
    percentage INTEGER DEFAULT 0
)
""")

conn.commit()