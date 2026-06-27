from langgraph.graph import StateGraph,START,END
from typing import TypedDict,Annotated
from langchain_core.messages import BaseMessage,HumanMessage
from langchain_groq import ChatGroq
from langgraph.graph.message import add_messages
from langgraph.checkpoint.memory import MemorySaver
from dotenv import load_dotenv
load_dotenv()

llm = ChatGroq(
    model_name="llama-3.3-70b-versatile",
    temperature=0.7
)

class ChatState(TypedDict):
  messages:Annotated[list[BaseMessage],add_messages]
  
  
def chat(state:ChatState):
  """take user query from state"""
  
  response=llm.invoke(state['messages'])
  
  return {'messages':[response]}

checkpoint=MemorySaver()

graph=StateGraph(ChatState)

graph.add_node('chat',chat)

graph.add_edge(START,'chat')
graph.add_edge('chat',END)

chatbot=graph.compile(checkpointer=checkpoint)
  