import streamlit as st
st.title("welcome to Home Page")
st.page_link("pages/dataview.py", label="Products", icon="📦")
st.page_link("pages/dashboard.py", label="Stats page", icon="📊")
st.page_link("pages/settings.py", label="Contact Us", icon="📞")