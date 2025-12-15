import streamlit as st

with st.form("registration Details"):
    name = st.text_input("Enter the name")
    email = st.text_input("Enter email")
    age = st.text_input("Age")
    sub = st.form_submit_button("Submit")
    if sub:
        if email == "" or ".com" not in email:
            st.error("Enter a valid email")
        else:
            st.success("login succesfully")
