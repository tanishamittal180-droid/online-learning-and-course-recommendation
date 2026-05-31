import streamlit as st

st.set_page_config(
    page_title="EduLearn AI",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 EduLearn AI")

st.markdown("""
### Learn Smarter with Personalized Recommendations
""")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Students",
        "5,000+"
    )

with col2:
    st.metric(
        "Courses",
        "100+"
    )

with col3:
    st.metric(
        "Certificates",
        "2,000+"
    )

with col4:
    st.metric(
        "Instructors",
        "50+"
    )

st.divider()

st.subheader("🔥 Trending Categories")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.info("🤖 Artificial Intelligence")

with c2:
    st.info("🌐 Web Development")

with c3:
    st.info("📊 Data Science")

with c4:
    st.info("🔒 Cyber Security")