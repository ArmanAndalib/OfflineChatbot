import streamlit as st
from app_core import rag_query

st.set_page_config(page_title="Persian Law Chatbot", layout="wide")
st.title("Persian Law Chatbot ⚖️")

query = st.text_input("سوال خود را وارد کنید:")

if st.button("ارسال") and query:
    with st.spinner("در حال پردازش…"):
        answer = rag_query(query)
        st.markdown(f"**پاسخ:** {answer}")
