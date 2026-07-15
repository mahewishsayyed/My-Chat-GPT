from langchain_community.llms import Ollama
import streamlit as st
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


#Creating my prompts
prompt = ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistant. Please respond to the question asked"),
        ("user","Question:{question}")
    ]
)

#Streamlit Title
st.title("My ChatGPT")
input_text=st.text_input("What question do you have in the mind")

#Ollama Gemma Model
llm =Ollama(model="llama3.2:1b")
output_parser=StrOutputParser()
chain = prompt|llm|output_parser

if input_text:
     st.write(chain.invoke({"question":input_text}))
