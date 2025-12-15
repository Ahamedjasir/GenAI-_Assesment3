import streamlit as st
st.header("personal Info")
st.write("name:Jasir")
st.image("D:\Myfiles\me.jpg")
st.subheader("role")
st.write("role:student")
with st.container():
    st.subheader("About me")
    st.markdown("""
 - iam a Genai developer
 - i am footballer
""")
    st.subheader("project details")
    st.markdown("""
my project :python opencv vir mouse
- i made it with python and opencv virtual mouse using hand gesture
""")
    st.subheader("skills")
    st.markdown("""
- java
- python

""")
    st.subheader("contact details")
    st.markdown("""
- email:jasir@gmail.com
- phone:9876543210
""")