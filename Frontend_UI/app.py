import streamlit as st
import requests

API_URL = "http://localhost:8000/query"

st.set_page_config(page_title="Data Assistant", layout="wide")

st.title("📊 Data Assistant")

if "chat" not in st.session_state:
    st.session_state.chat = []

# show chat history
for msg in st.session_state.chat:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# input
question = st.chat_input("Ask a question about your data...")

if question:
    # user message
    st.session_state.chat.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    with st.spinner("Thinking... 🤖"):
        response = requests.get(API_URL, params={"q": question})
        data = response.json()

    answer = data["answer"]

    # assistant message
    st.session_state.chat.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.success(answer)