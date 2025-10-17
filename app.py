import streamlit as st 
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_community.llms import Ollama 


import os 
from dotenv import load_dotenv

load_dotenv()
os.environ['LANGCHAIN_API_KEY']=os.getenv("LANGCHAIN_API_KEY")
os.environ['LANGCHAIN_TRACING_V2']="true"
os.environ["LANGCHAIN_PROJECT"]="Q&A Chatbot With Ollama"

#prompt template 

prompt = ChatPromptTemplate.from_messages(
    [
        ("system","You are a helpful assistant. please response to the user query "),
        ("user","question:{question}")
    ]
)

def generate_response(question,engine,temperature,max_tokens):
    #temp from 0----->1 near 1 creative
    llm=Ollama(model=engine)
    output_parser=StrOutputParser()
    chain = prompt |llm|output_parser
    answer = chain.invoke({'question':question})
    return answer

    
    
    
    
    
#title 
st.title("Enhanced Q&A Chatbot")

#sidebar
st.sidebar.title("settings")
llm =st.sidebar.selectbox("select a model",["mxbai-embed-large","llama3","gemma:2b"])
engine =llm
temperature =st.sidebar .slider("temperature",min_value=0.0,max_value=1.0,value=0.7)
max_tokens = st.sidebar.slider("max_tokens",min_value=50,max_value=300,value=150)

st.write("go ahead and ask any question")
user_input=st.text_input("you:")

if user_input:
    response = generate_response(user_input,engine,temperature,max_tokens)
    st.write(response)
else:
    st.write("please provide the query")