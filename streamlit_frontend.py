
import streamlit as st
from langchain_core.messages import HumanMessage,AIMessage,ToolMessage
from backend import chatbot_graph,retrive_all_thread
import uuid
from utility_function import generate_thread,reset_chat,add_thread,load_conversation




st.title("Chatbot with LangGraph")



#--- session function -------


if "message" not in st.session_state:
    st.session_state["message"] = []

if "thread" not in st.session_state:
    st.session_state["thread"]=generate_thread()


if "chat_thread" not in st.session_state:
    st.session_state["chat_thread"]=retrive_all_thread()


add_thread(st.session_state["thread"])

#---- side bar--------

st.sidebar.title("langraph chatbot")

st.sidebar.header("My conversation")

if st.sidebar.button('New Chat'):
    reset_chat()

for thread in st.session_state["chat_thread"][::-1]:
    if st.sidebar.button(str(thread)):
        st.session_state["thread"]=thread
        message=load_conversation(thread)
        temp_message=[]

        for msg in message:
            if isinstance(msg,HumanMessage):
                role ="user"
            else:
                role="assistant"
            temp_message.append({"role":role,"content":msg.text})
        st.session_state["message"]=temp_message


#--------- main UI ---------


for message in st.session_state["message"]:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Type here...")



if user_input:

    st.session_state["message"].append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.text(user_input)


    CONFIG = {'configurable': {'thread_id': st.session_state['thread']}}



    with st.chat_message("assistant"):
        status_holder = {"box": None}
        def ai_only_stream():
            for message_chunk, metadata in chatbot_graph.stream(
                {"messages": [HumanMessage(content=user_input)]},
                config=CONFIG,
                stream_mode="messages"
            ):
                # Lazily create & update the SAME status container when any tool runs
                if isinstance(message_chunk, ToolMessage):
                    tool_name = getattr(message_chunk, "name", "tool")
                    if status_holder["box"] is None:
                        status_holder["box"] = st.status(
                            f"🔧 Using `{tool_name}` …", expanded=True
                        )
                    else:
                        status_holder["box"].update(
                            label=f"🔧 Using `{tool_name}` …",
                            state="running",
                            expanded=True,
                        )
                if isinstance(message_chunk, AIMessage):
                    # yield only assistant tokens
                    yield message_chunk.text

        ai_message = st.write_stream(ai_only_stream())
        if status_holder["box"] is not None:
            status_holder["box"].update(
                label="✅ Tool finished", state="complete", expanded=False
            )

    st.session_state['message'].append({'role': 'assistant', 'content': ai_message})