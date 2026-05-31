import streamlit as st
import pandas as pd

from database import conn, cursor

st.title("📈 Progress Tracking")

if "user" not in st.session_state:

    st.warning("Please Login First")

else:

    user_email = st.session_state["user"]

    enrolled = pd.read_sql(
        f"""
        SELECT *
        FROM enrollments
        WHERE user_email='{user_email}'
        """,
        conn
    )

    st.subheader("Your Enrollments")

    st.dataframe(
        enrolled,
        use_container_width=True
    )

    course_id = st.number_input(
        "Course ID",
        min_value=1,
        step=1
    )

    progress = st.slider(
        "Completion %",
        0,
        100,
        0
    )

    if st.button("Update Progress"):

        cursor.execute(
            """
            INSERT INTO progress
            (user_email,course_id,completion)
            VALUES(?,?,?)
            """,
            (
                user_email,
                int(course_id),
                progress
            )
        )

        conn.commit()

        st.success(
            "Progress Updated Successfully"
        )

    progress_df = pd.read_sql(
        f"""
        SELECT *
        FROM progress
        WHERE user_email='{user_email}'
        """,
        conn
    )

    st.subheader("Progress Records")

    st.dataframe(
        progress_df,
        use_container_width=True
    )