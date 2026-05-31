import streamlit as st
import pandas as pd

from database import conn

st.title("🎯 Recommended Courses")

if "user" not in st.session_state:

    st.warning("Please Login First")

else:

    user_email = st.session_state["user"]

    user_df = pd.read_sql(
        f"""
        SELECT *
        FROM users
        WHERE email='{user_email}'
        """,
        conn
    )

    skills = user_df.iloc[0]["skills"]

    user_skills = skills.split(",")

    courses_df = pd.read_sql(
        "SELECT * FROM courses",
        conn
    )

    recommended = []

    for _, row in courses_df.iterrows():

        course_skills = row["skills"]

        if any(
            skill.strip().lower()
            in course_skills.lower()
            for skill in user_skills
        ):
            recommended.append(row)

    if recommended:

        rec_df = pd.DataFrame(recommended)

        st.dataframe(
            rec_df,
            use_container_width=True
        )

    else:

        st.info(
            "No matching recommendations found"
        )