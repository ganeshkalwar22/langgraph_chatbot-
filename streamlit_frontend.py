import streamlit as st
from langchain_core.messages import HumanMessage
from backend import chatbot_graph



st.title("Chatbot with LangGraph")



if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Define Config with thread_id for memory

config = {"configurable": {"thread_id": "thread1"}}

# Display conversation history from session state

for message in st.session_state["messages"]:
    with st.chat_message(message["role"]):
      st.write(message["content"])


user_input = st.chat_input("Type here...")


if user_input:
    # Display and Store User Message
    with st.chat_message("user"):
        st.write(user_input)
        st.session_state["messages"].append({"role": "user", "content": user_input})


    
    response = chatbot_graph.invoke(
        {"messages": [HumanMessage(content=user_input)]}, 
        config=config
    )

    # Extract AI response
    ai_message = response["messages"][-1].text

    # Display and Store AI Response
    with st.chat_message("assistant"):
        st.write(ai_message)
    st.session_state["messages"].append({"role": "assistant", "content": ai_message})
    
