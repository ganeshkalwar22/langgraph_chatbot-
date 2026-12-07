from typing import Annotated
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.checkpoint.memory import MemorySaver
from dotenv import load_dotenv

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
memory = MemorySaver()

chatbot_graph = graph.compile(checkpointer=memory)
