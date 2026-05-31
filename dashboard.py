import streamlit as st
import pandas as pd

from database import conn

st.title("🎓 Learner Dashboard")

if "user" not in st.session_state:

    st.warning("Please Login First")

else:

    email = st.session_state["user"]

    st.success(
        f"Welcome {email}"
    )

    total_courses = pd.read_sql(
        f"""
        SELECT COUNT(*)
        as total
        FROM enrollments
        WHERE user_email='{email}'
        """,
        conn
    )

    total_progress = pd.read_sql(
        f"""
        SELECT AVG(completion)
        as avg_progress
        FROM progress
        WHERE user_email='{email}'
        """,
        conn
    )

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Enrolled Courses",
            int(total_courses["total"][0])
        )

    with col2:

        avg = total_progress[
            "avg_progress"
        ][0]

        if pd.isna(avg):
            avg = 0

        st.metric(
            "Average Progress %",
            round(avg, 2)
        )

    st.subheader("Recent Progress")

    progress_df = pd.read_sql(
        f"""
        SELECT *
        FROM progress
        WHERE user_email='{email}'
        """,
        conn
    )

    st.dataframe(
        progress_df,
        use_container_width=True
    )