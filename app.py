import streamlit as st
import os

# -------------------------------
# PAGE CONFIG
# -------------------------------

st.set_page_config(
    page_title="EduLearn AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -------------------------------
# SIDEBAR
# -------------------------------

with st.sidebar:

    st.title("🎓 EduLearn AI")

    st.markdown("---")

    if "logged_in" in st.session_state:

        st.success(
            f"Welcome\n\n{st.session_state['name']}"
        )

        st.write(
            f"📧 {st.session_state['email']}"
        )

    else:

        st.warning(
            "Not Logged In"
        )

    st.markdown("---")

    st.markdown("""
### Navigation

Use the pages menu above:

🏠 Home

📝 Register

🔐 Login

📚 Courses

🎯 Recommendations

📈 Progress

📊 Analytics

🎓 Dashboard
""")

    st.markdown("---")

    st.caption(
        "EduLearn AI v1.0"
    )

# -------------------------------
# HERO SECTION
# -------------------------------

st.title("🎓 EduLearn AI")

st.markdown("""
## Learn Smarter with Personalized Recommendations

Build your skills with AI-powered learning recommendations,
track your progress, earn certificates, and achieve your goals.
""")

# -------------------------------
# STATS
# -------------------------------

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

st.markdown("---")

# -------------------------------
# FEATURE SECTION
# -------------------------------

st.subheader("🚀 Platform Features")

c1, c2, c3 = st.columns(3)

with c1:

    st.info("""
### 📚 Smart Learning

Browse professional courses

Search by category

Easy enrollment
""")

with c2:

    st.info("""
### 🎯 AI Recommendations

Skill-based suggestions

Interest matching

Personalized learning
""")

with c3:

    st.info("""
### 📈 Progress Tracking

Monitor completion

Learning analytics

Performance dashboard
""")

st.markdown("---")

# -------------------------------
# TRENDING CATEGORIES
# -------------------------------

st.subheader("🔥 Trending Categories")

cat1, cat2, cat3, cat4 = st.columns(4)

with cat1:
    st.success("🤖 Artificial Intelligence")

with cat2:
    st.success("🌐 Web Development")

with cat3:
    st.success("📊 Data Science")

with cat4:
    st.success("🔒 Cyber Security")

st.markdown("---")

# -------------------------------
# HOW IT WORKS
# -------------------------------

st.subheader("⚙️ How It Works")

step1, step2, step3, step4 = st.columns(4)

with step1:
    st.write("📝 Register")

with step2:
    st.write("🔐 Login")

with step3:
    st.write("📚 Enroll in Courses")

with step4:
    st.write("🎯 Get Recommendations")

st.markdown("---")

# -------------------------------
# LOGIN STATUS
# -------------------------------

if "logged_in" in st.session_state:

    st.success(
        f"Currently Logged In as: {st.session_state['name']}"
    )

else:

    st.warning(
        "Please Register and Login to access all features."
    )

st.markdown("---")

# -------------------------------
# FOOTER
# -------------------------------

st.markdown("""
<center>

### 🎓 EduLearn AI

Online Learning & Course Recommendation Platform

Built with ❤️ using Streamlit, SQLite, Pandas and Machine Learning

</center>
""", unsafe_allow_html=True)