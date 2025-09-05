from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st
import os
from config import validate_config, OPENAI_API_KEY, LANGCHAIN_API_KEY, LANGCHAIN_TRACING_V2

# Validate configuration
try:
    validate_config()
except ValueError as e:
    st.error(str(e))
    st.info("Please create a .env file in the chatbot directory with your OpenAI API key.")
    st.stop()

# Set environment variables
os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY
os.environ["LANGCHAIN_TRACING_V2"] = LANGCHAIN_TRACING_V2

if LANGCHAIN_API_KEY:
    os.environ["LANGCHAIN_API_KEY"] = LANGCHAIN_API_KEY

## Prompt Template

prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a funny and friendly chatbot. Always add humor, emojis, and casual tone to make the conversation light and fun."),
        ("user", "Question:{question}")
    ]
)

## streamlit framework

st.title('Langchain Demo With OPENAI API')
input_text = st.text_input("Search the topic u want")

# openAI LLm 
llm = ChatOpenAI(model="gpt-5-nano")  # Fixed model name
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_text:
    st.write(chain.invoke({'question': input_text}))