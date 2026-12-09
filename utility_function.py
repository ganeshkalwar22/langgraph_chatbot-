
import streamlit as st
from langchain_core.messages import HumanMessage,AIMessage
from backend import chatbot_graph
import uuid



#----utility function --------

def generate_thread():
    thread=uuid.uuid4()
    return thread 


def add_thread(thread):
    if thread not in st.session_state.chat_thread:
        st.session_state.chat_thread.append(thread)



def load_conversation(thread):
    state=chatbot_graph.get_state(config={"configurable":{"thread_id":thread}})
    return state.values.get('messages',[])


def reset_chat():
    thread = generate_thread()
    st.session_state['thread'] = thread
    add_thread(st.session_state['thread'])
    st.session_state['message'] = []