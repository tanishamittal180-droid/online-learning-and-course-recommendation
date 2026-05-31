import streamlit as st
import pandas as pd
from utils.db import conn

st.title("📚 Explore Courses")

# Search Box
search = st.text_input(
    "🔍 Search Courses",
    key="course_search"
)

# Load Courses
courses = pd.read_sql(
    "SELECT * FROM courses",
    conn
)

# Search Filter
if search.strip():

    courses = courses[
        courses["title"].str.contains(
            search,
            case=False,
            na=False
        )
    ]

# No Courses Found
if courses.empty:

    st.warning("No courses found")

# Show Courses
else:

    for _, course in courses.iterrows():

        st.markdown("---")

        col1, col2 = st.columns([1, 2])

        with col1:

            # Course Images
            image_map = {

                "Python Masterclass":
                "https://images.unsplash.com/photo-1526379095098-d400fd0bf935",

                "Machine Learning":
                "https://images.unsplash.com/photo-1485827404703-89b55fcc595e",

                "Data Science Bootcamp":
                "https://images.unsplash.com/photo-1551288049-bebda4e38f71",

                "Web Development":
                "https://images.unsplash.com/photo-1461749280684-dccba630e2f6",

                "Cyber Security":
                "https://images.unsplash.com/photo-1510511459019-5dda7724fd87"
            }

            image_url = image_map.get(
                course["title"],
                "https://via.placeholder.com/300"
            )

            st.image(
                image_url,
                use_container_width=True
            )

        with col2:

            st.subheader(
                course["title"]
            )

            st.write(
                f"📂 Category: {course['category']}"
            )

            st.write(
                course["description"]
            )

            st.write("⭐ 4.8 Rating")

            if st.button(
                "Enroll Now",
                key=f"enroll_{course['id']}"
            ):

                if "logged_in" not in st.session_state:

                    st.error(
                        "Please Login First"
                    )

                else:

                    cursor = conn.cursor()

                    # Check already enrolled
                    cursor.execute(
                        """
                        SELECT *
                        FROM enrollments
                        WHERE email=? AND course_id=?
                        """,
                        (
                            st.session_state["email"],
                            int(course["id"])
                        )
                    )

                    already = cursor.fetchone()

                    if already:

                        st.warning(
                            "Already Enrolled"
                        )

                    else:

                        cursor.execute(
                            """
                            INSERT INTO enrollments
                            (email, course_id)
                            VALUES (?, ?)
                            """,
                            (
                                st.session_state["email"],
                                int(course["id"])
                            )
                        )

                        conn.commit()

                        st.success(
                            f"Successfully enrolled in {course['title']}"
                        )