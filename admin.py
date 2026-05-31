import streamlit as st
from utils.db import conn

st.title("⚙️ Admin Panel")

password = st.text_input(
    "Admin Password",
    type="password",
    key="admin_pass"
)

if password != "admin123":

    st.info(
        "Enter Admin Password to Continue"
    )

    st.stop()

st.success(
    "✅ Admin Access Granted"
)

st.subheader("➕ Add New Course")

title = st.text_input(
    "Course Title",
    key="title"
)

category = st.text_input(
    "Category",
    key="category"
)

description = st.text_area(
    "Description",
    key="desc"
)

image = st.text_input(
    "Image URL",
    key="image"
)

if st.button(
    "Add Course",
    key="add_course"
):

    if not title:

        st.error(
            "Enter Course Title"
        )

    else:

        cursor = conn.cursor()

        cursor.execute(
            """
            INSERT INTO courses
            (
                title,
                category,
                description,
                image
            )
            VALUES(?,?,?,?)
            """,
            (
                title,
                category,
                description,
                image
            )
        )

        conn.commit()

        st.success(
            "🎉 Course Added Successfully"
        )
        st.divider()

st.subheader("📚 Existing Courses")

cursor = conn.cursor()

courses = cursor.execute(
    "SELECT * FROM courses"
).fetchall()

for course in courses:

    st.write(
        f"📖 {course[1]}"
    )
    cursor = conn.cursor()

total_courses = cursor.execute(
    "SELECT COUNT(*) FROM courses"
).fetchone()[0]

st.metric(
    "Total Courses",
    total_courses
)