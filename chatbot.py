from langchain_groq import ChatGroq
from dotenv import load_dotenv
import streamlit as st
import os

load_dotenv()

st.title("🦈 Chatbot")
llm = ChatGroq(model='llama-3.1-8b-instant', api_key=os.getenv('GROQ_API_KEY'))

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

user_query = st.text_input("Ask me anything...")

if st.button("Send"):
    st.session_state.chat_history.append({"role": "user", "content": user_query})
    response = llm.invoke(st.session_state.chat_history)
    st.session_state.chat_history.append({"role": "assistant", "content": response.content})
    st.write(f"Bot: {response.content}")
