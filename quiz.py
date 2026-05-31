import streamlit as st

st.title("📝 Course Quiz")

questions = [

{
"question":
"What is Python?",

"options":
[
"Snake",
"Programming Language",
"Database"
],

"answer":
"Programming Language"
},

{
"question":
"Which library is used for Data Analysis?",

"options":
[
"Pandas",
"React",
"HTML"
],

"answer":
"Pandas"
}

]

score = 0

for i, q in enumerate(questions):

    st.subheader(
        q["question"]
    )

    selected = st.radio(
        "Choose Answer",
        q["options"],
        key=i
    )

    if selected == q["answer"]:
        score += 1

if st.button("Submit Quiz"):

    st.success(
        f"Score: {score}/{len(questions)}"
    )

    if score >= 2:

        st.balloons()

        st.success(
            "Quiz Passed 🎉"
        )

    else:

        st.error(
            "Quiz Failed"
        )