import streamlit as st
from chatbot import ask_model, init_chatbot

st.set_page_config(layout="centered")

st.title('Linux Chatbot')

if 'messages' not in st.session_state:
    st.session_state.messages = []

if 'conversation' not in st.session_state:
    st.session_state.conversation = init_chatbot()


for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("Type Something...")
if prompt:
    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.spinner("Thinking..."):
        (contexts, response) = ask_model(prompt, st.session_state.conversation)

    with st.chat_message("assistant"):
        st.markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
    print(f"-------------------------------\n\r{st.session_state.conversation.memory.buffer}")