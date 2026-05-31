import streamlit as st
import pandas as pd

from database import conn, cursor

st.title("📚 Course Catalog")

courses = pd.read_sql(
    "SELECT * FROM courses",
    conn
)

st.dataframe(
    courses,
    use_container_width=True
)

course_id = st.number_input(
    "Enter Course ID",
    min_value=1,
    step=1
)

if st.button("Enroll"):

    if "user" not in st.session_state:

        st.error("Please Login First")

    else:

        cursor.execute(
            """
            INSERT INTO enrollments
            (user_email,course_id)
            VALUES(?,?)
            """,
            (
                st.session_state["user"],
                int(course_id)
            )
        )

        conn.commit()

        st.success("Course Enrolled Successfully")