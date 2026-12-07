
import streamlit as st
from langchain_core.messages import HumanMessage
from backend import chatbot_graph

st.title("Chatbot with LangGraph")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

config = {"configurable": {"thread_id": "thread1"}}

for message in st.session_state["messages"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Type here...")

if user_input:

    with st.chat_message("user"):
        st.write(user_input)

    st.session_state["messages"].append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("assistant"):

        ai_message = st.write_stream(
            message_chunk.content
            for message_chunk, metadata in chatbot_graph.stream(
                {"messages": [HumanMessage(content=user_input)]},
                config=config,
                stream_mode="messages"
            )
        )

    st.session_state["messages"].append({
        "role": "assistant",
        "content": ai_message
    })
