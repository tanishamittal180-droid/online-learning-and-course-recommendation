import streamlit as st
import pandas as pd
from utils.db import conn

st.title("🎯 Recommended Courses")

if "logged_in" not in st.session_state:

    st.warning("Please Login First")
    st.stop()

email = st.session_state["email"]

courses = pd.read_sql(
    "SELECT * FROM courses",
    conn
)

enrollments = pd.read_sql(
    f"""
    SELECT *
    FROM enrollments
    WHERE email='{email}'
    """,
    conn
)

if enrollments.empty:

    st.info(
        "Enroll in courses to get recommendations"
    )

else:

    enrolled_ids = (
        enrollments["course_id"]
        .tolist()
    )

    recommendations = courses[
        ~courses["id"].isin(
            enrolled_ids
        )
    ]

    if recommendations.empty:

        st.success(
            "You have enrolled in all available courses"
        )

    else:

        for _, course in recommendations.iterrows():

            st.subheader(
                course["title"]
            )

            st.write(
                course["description"]
            )

            st.write(
                f"Category: {course['category']}"
            )

            st.divider()