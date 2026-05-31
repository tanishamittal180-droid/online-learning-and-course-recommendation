import streamlit as st
from utils.db import conn

st.title("🔐 Login")

email = st.text_input(
    "Email",
    key="login_email"
)

password = st.text_input(
    "Password",
    type="password",
    key="login_password"
)

if st.button("Login", key="login_btn"):

    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT * FROM users
        WHERE email=? AND password=?
        """,
        (email, password)
    )

    user = cursor.fetchone()

    if user:

        st.session_state["logged_in"] = True
        st.session_state["email"] = email
        st.session_state["name"] = user[1]

        st.success("Login Successful ✅")

    else:

        st.error("Invalid Email or Password")