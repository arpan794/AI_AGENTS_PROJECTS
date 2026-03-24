import streamlit as st
import requests

st.title("AI Research & Task Automation Agent")

user_input = st.text_input("Ask a question:")

if st.button("Submit"):
    response = requests.post(
        "http://localhost:5000/query",
        json={"query": user_input}
    )
    st.write(response.json()["response"])