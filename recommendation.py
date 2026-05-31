import pandas as pd

def recommend_courses(
    user_skills,
    courses
):

    recommended = []

    for _, course in courses.iterrows():

        text = (
            str(course["title"])
            +
            str(course["description"])
            +
            str(course["category"])
        ).lower()

        for skill in user_skills:

            if skill.lower() in text:

                recommended.append(course)

                break

    return pd.DataFrame(
        recommended
    )