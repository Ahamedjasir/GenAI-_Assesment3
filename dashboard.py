import streamlit as st

file=st.file_uploader("upload you docs",type=["jpg","jpeg","xls","mp4"])
with st.expander("preview"):
            if file:
                name=file.name
                if name.endswith("jpg") or name.endswith("jpeg"):
                    st.image(file)
                elif name.endswith("xls"):
                    rd=pd.read_excel(file)
                    st.line_chart(rd)
                    st.bar_chart(rd)
                    st.scatter_chart(rd)
                elif name.endswith("mp4"):
                    st.video(file)