import streamlit as st
import pandas as pd
st.header("Our Stats")
df=pd.read_excel(r"D:\excel.xls")
st.bar_chart(df.head())
st.page_link(label="Home",page="web.py",icon="🏡")