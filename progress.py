import streamlit as st
import pandas as pd

from utils.db import conn

st.title("📈 Progress Tracker")

if "logged_in" not in st.session_state:

    st.warning("Please Login First")
    st.stop()

email = st.session_state["email"]

enrollments = pd.read_sql(
    f"""
    SELECT *
    FROM enrollments
    WHERE email='{email}'
    """,
    conn
)

courses = pd.read_sql(
    """
    SELECT *
    FROM courses
    """,
    conn
)

cursor = conn.cursor()

for _, enroll in enrollments.iterrows():

    course = courses[
        courses["id"]
        ==
        enroll["course_id"]
    ]

    if course.empty:
        continue

    title = course.iloc[0]["title"]

    st.subheader(title)

    progress = st.slider(
        f"{title}",
        0,
        100,
        0,
        key=enroll["course_id"]
    )

    if st.button(
        f"Update {title}",
        key=f"btn{enroll['course_id']}"
    ):

        cursor.execute(
            """
            INSERT INTO progress
            (email,course_id,percentage)
            VALUES(?,?,?)
            """,
            (
                email,
                enroll["course_id"],
                progress
            )
        )

        conn.commit()

        st.success(
            "Progress Updated"
        )