from dotenv import load_dotenv
from langchain_groq import ChatGroq
import streamlit as st
import os

load_dotenv()
GROQ_API_KEY = os.getenv('GROQ_API_KEY')
print(GROQ_API_KEY)  

st.set_page_config(page_title='best chatbot', page_icon="🦈", layout="centered", initial_sidebar_state='expanded')

llm = ChatGroq(model='llama-3.1-8b-instant', temperature=0.2, api_key=GROQ_API_KEY)

user_query = st.text_input("Please enter your question")

response = llm.invoke(user_query)
st.write(response.content)