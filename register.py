import streamlit as st
from database import conn, cursor

st.title("📝 Student Registration")

name = st.text_input("Full Name")
email = st.text_input("Email")
password = st.text_input("Password", type="password")

skills = st.text_input(
    "Skills (Example: Python,ML,React)"
)

interests = st.text_input(
    "Interests (Example: AI,Web Development)"
)

if st.button("Register"):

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
                skills,
                interests
            )
        )

        conn.commit()

        st.success("Registration Successful")

    except:
        st.error("Email already exists")