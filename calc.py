import streamlit as st
num1=st.number_input("enter the first number")
num2=st.number_input("enter the second number")
ari=st.selectbox("select the operation",["+","-","*","/"])
if ari=="+":
    add=num1+num2
    st.write(add)
elif ari=="-":
    sub=num1-num2
    st.write(sub)
elif ari=="*":
    mul=num1*num2
    st.write(mul)
else:
    div=num1/num2
    st.write(div)