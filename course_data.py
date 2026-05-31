from database import cursor, conn

courses = [

("Python Programming",
"Programming",
"Python",
"Learn Python from scratch"),

("Web Development",
"Development",
"HTML,CSS,JavaScript",
"Complete Web Development"),

("Machine Learning",
"AI",
"Python,ML",
"Machine Learning Fundamentals"),

("Data Science",
"Data",
"Python,Pandas",
"Data Science with Python"),

("Cyber Security",
"Security",
"Network,Security",
"Ethical Hacking Basics"),

("React Development",
"Frontend",
"React,JavaScript",
"Modern React Course")
]

cursor.executemany("""
INSERT INTO courses(title,category,skills,description)
VALUES(?,?,?,?)
""", courses)

conn.commit()