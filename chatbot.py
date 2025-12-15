import streamlit as st
from groq import Groq

client = Groq(api_key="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")

st.title("Chat Bot")
sysprompt = "chating Ai"

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": sysprompt}
    ]

for msg in st.session_state.messages:
    if msg["role"] != "system":
        st.chat_message(msg["role"]).write(msg["content"])

usrinput = st.chat_input("Enter your message...")

if usrinput:
    st.session_state.messages.append({"role": "user", "content": usrinput})
    st.chat_message("user").write(usrinput)

    
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=st.session_state.messages,
        temperature=0.7,
        max_completion_tokens=8192,
        top_p=1
    )

    output = response.choices[0].message.content
    st.session_state.messages.append({"role": "assistant", "content": output})
    st.chat_message("assistant").write(output)

res=st.button("reset")
if res:
    st.session_state.messages=[]
    st.rerun()