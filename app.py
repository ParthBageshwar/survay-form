import streamlit as st
from database import create_table, insert_response

create_table()

st.set_page_config(
    page_title="Survey Form",
    page_icon="📋",
    layout="centered"
)

st.title("📋 Quick Survey")

st.write("Please answer these 5 simple questions.")

with st.form("survey_form"):

    name = st.text_input("Your Name")

    q1 = st.text_input("1. What is your favorite food?")
    q2 = st.text_input("2. What is your favorite color?")
    q3 = st.text_input("3. Which city do you live in?")
    q4 = st.text_input("4. What is your dream job?")
    q5 = st.text_input("5. Do you like technology?")

    submitted = st.form_submit_button("Submit")

    if submitted:

        if name == "":
            st.error("Please enter your name.")
        else:
            insert_response(
                name,
                q1,
                q2,
                q3,
                q4,
                q5
            )

            st.success("Thank you! Your response has been recorded.")