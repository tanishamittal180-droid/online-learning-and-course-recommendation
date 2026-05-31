import streamlit as st
import pandas as pd

from utils.db import conn

st.title("🎓 Student Dashboard")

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

total_courses = len(enrollments)

st.subheader(
    f"Welcome {st.session_state['name']}"
)

col1, col2, col3 = st.columns(3)

col1.metric(
    "Enrolled Courses",
    total_courses
)

col2.metric(
    "Completed",
    0
)

col3.metric(
    "Certificates",
    0
)

st.divider()

st.subheader(
    "My Courses"
)

if total_courses == 0:

    st.info(
        "No Courses Enrolled Yet"
    )

else:

    courses = pd.read_sql(
        """
        SELECT *
        FROM courses
        """,
        conn
    )

    for _, enroll in enrollments.iterrows():

        course = courses[
            courses["id"]
            ==
            enroll["course_id"]
        ]

        if not course.empty:

            st.success(
                course.iloc[0]["title"]
            )