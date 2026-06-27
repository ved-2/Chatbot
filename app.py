from agentic_chatbot_backend import chatbot
from langchain_core.messages import BaseMessage,HumanMessage,SystemMessage
import streamlit as st



CONFIG={'configurable':{'thread_id':'thread-1'}}

st.title("Agentic chatbot with Langgraph")

if 'message_history' not in st.session_state:
  st.session_state['message_history']=[]
  

for message in st.session_state['message_history']:
  with st.chat_message(message['role']):
    st.text(message['content'])



SYSTEM_PROMPT = """
You are a helpful AI assistant.
Answer questions clearly and concisely.
"""
user_input=st.chat_input('type here')

if user_input :
  
  st.session_state['message_history'].append({'role':'user','content':user_input})
  
  with st.chat_message('user'):
    st.text(user_input)


  with st.chat_message('assistant'):
   ai_message=st.write_stream(message_chunk.content for message_chunk ,metadata in chatbot.stream(
     {'messages':[HumanMessage(content=user_input),                SystemMessage(content=SYSTEM_PROMPT),],},config=({'configurable':{'thread_id':'thread-1'}}),stream_mode='messages'
   ))
    
  st.session_state['message_history'].append({'role':'assistant','content':ai_message})
  
