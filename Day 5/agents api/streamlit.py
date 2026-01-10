import streamlit as st
import requests

st.set_page_config(page_title="LangGraph Chatbot", layout="centered")
st.title("LangGraph Chatbot 💬")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
user_input = st.chat_input("Ask me anything about stocks, finance, etc...")
if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # Send request to LangGraph API
    response = requests.post(
        "http://127.0.0.1:8000/get_model_response",
        headers={"accept": "application/json", "Content-Type": "application/json"},
        json={"query": user_input}
    )

    # Parse and display response
    if response.status_code == 200:
        reply = response.json()
        st.session_state.messages.append({"role": "assistant", "content": reply})
        with st.chat_message("assistant"):
            st.markdown(reply)
    else:
        error_msg = "Oops! Something went wrong with the API."
        st.session_state.messages.append({"role": "assistant", "content": error_msg})
        with st.chat_message("assistant"):
            st.markdown(error_msg)