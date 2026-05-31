import streamlit as st
from utils.db import conn

st.title("📝 Student Registration")

name = st.text_input(
    "Full Name",
    key="register_name"
)

email = st.text_input(
    "Email",
    key="register_email"
)

password = st.text_input(
    "Password",
    type="password",
    key="register_password"
)

skills = st.multiselect(
    "Select Skills",
    [
        "Python",
        "Java",
        "SQL",
        "HTML",
        "CSS",
        "JavaScript",
        "React",
        "Machine Learning"
    ],
    key="register_skills"
)

interests = st.multiselect(
    "Select Interests",
    [
        "AI",
        "Data Science",
        "Web Development",
        "Cyber Security",
        "Cloud Computing"
    ],
    key="register_interests"
)

if st.button("Register", key="register_btn"):

    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            INSERT INTO users
            (name,email,password,skills,interests)
            VALUES(?,?,?,?,?)
            """,
            (
                name,
                email,
                password,
                ",".join(skills),
                ",".join(interests)
            )
        )

        conn.commit()

        st.success("Registration Successful ✅")

    except Exception as e:
        st.error(f"Error: {e}")