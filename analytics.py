import streamlit as st
import pandas as pd
import plotly.express as px

from utils.db import conn

st.title("📊 Learning Analytics")

progress = pd.read_sql(
    """
    SELECT *
    FROM progress
    """,
    conn
)

if progress.empty:

    st.warning(
        "No Progress Available"
    )

else:

    fig = px.bar(
        progress,
        x="course_id",
        y="percentage",
        title="Course Progress"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )