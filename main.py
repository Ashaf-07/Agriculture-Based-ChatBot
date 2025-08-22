# main.py

import streamlit as st
from chatbot_logic import get_chat_response

st.set_page_config(page_title="AgroBot - Agri & Weather Assistant")
st.title("🤖 AgroBot - Your Agriculture & Weather Chat Assistant")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_input = st.chat_input("Ask about agriculture or today's weather...")

if user_input:
    st.session_state.chat_history.append(("You", user_input))
    response = get_chat_response(user_input)
    st.session_state.chat_history.append(("AgroBot", response))

for speaker, message in st.session_state.chat_history:
    with st.chat_message(speaker):
        st.write(message)
