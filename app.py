import streamlit as st
import groq as Groq

st.set_page_config(page_title = "myapp_llm",layout = "centered")
st.title("AI Interview Assistant")
st.caption("Launced by Guru")
st.caption("This application generates Questions and answers for interviews")
role = st.selectbox("Job role",["Python Developer","ML Developer","Data Analyst","Software Engineer","DevOps Engineer","Network Engineer"])
role = st.selectbox("Difficulty",["begineer","intermediate","Advancer"])
