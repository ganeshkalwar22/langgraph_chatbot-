from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.sqlite import SqliteSaver
from dotenv import load_dotenv
import sqlite3

load_dotenv()

class State(TypedDict):
    messages: Annotated[list, add_messages]

graph = StateGraph(State)
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

def chatbot(state: State):
    return {"messages": [llm.invoke(state["messages"])]}
#add nodes 
graph.add_node("chatbot", chatbot)

# add edges 
graph.add_edge(START, "chatbot")
graph.add_edge("chatbot", END)

# compile
conn=sqlite3.connect(database='chatbot.db',check_same_thread=False)
checkpointer=SqliteSaver(conn=conn)

chatbot_graph = graph.compile(checkpointer=checkpointer)

def retrive_all_thread():
    all_thread=set()
    for checkpoint in checkpointer.list(None):
        all_thread.add(checkpoint.config['configurable']['thread_id'])

    return list(all_thread)

