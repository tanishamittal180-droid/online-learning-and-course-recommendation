import streamlit as st
from database import conn, cursor

st.title("🔐 Login")

email = st.text_input("Email")
password = st.text_input(
    "Password",
    type="password"
)

if st.button("Login"):

    cursor.execute(
        """
        SELECT * FROM users
        WHERE email=? AND password=?
        """,
        (
            email,
            password
        )
    )

    user = cursor.fetchone()

    if user:

        st.session_state["user"] = email

        st.success("Login Successful")

    else:
        st.error("Invalid Credentials")