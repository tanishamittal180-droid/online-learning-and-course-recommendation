from utils.db import conn

cursor = conn.cursor()

courses = [

(
"Python Masterclass",
"Programming",
"Learn Python from Beginner to Advanced",
"python"
),

(
"Machine Learning",
"AI",
"Complete Machine Learning Course",
"ml"
),

(
"Data Science Bootcamp",
"Data Science",
"Learn Data Analysis and Visualization",
"data"
),

(
"Web Development",
"Development",
"HTML CSS JavaScript React",
"web"
),

(
"Cyber Security",
"Security",
"Ethical Hacking Fundamentals",
"cyber"
)

]

cursor.executemany(
"""
INSERT INTO courses
(title, category, description, image)
VALUES (?, ?, ?, ?)
""",
courses
)

conn.commit()

print("Courses Added Successfully")