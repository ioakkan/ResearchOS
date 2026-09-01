import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000"

# uv run streamlit run src/researchos/app/frontend/app.py

#  uv run python -m streamlit run src/researchos/app/frontend/app.py



# Helper functions 

def new_chat():
    st.session_state.messages = []
    st.session_state.conversation_id = None


# -------------------------
# Page configuration
# -------------------------


st.set_page_config(
    page_title="ResearchOS",
    page_icon="🔬",
)

st.title("ResearchOS")
st.caption("AI Research Assistant")


# -------------------------
# Session state
# -------------------------

if "conversation_id" not in st.session_state:
    st.session_state.conversation_id = None


if "messages" not in st.session_state:
    st.session_state.messages = []


# -------------------------
#  Load old conversation
# -------------------------

for message in st.session_state.messages:

     with st.chat_message(message["role"]):
        st.write(message["content"])



#-------------------------
# # Sidebar-Old conversations
#-------------------------

response = requests.get(
        f"{API_URL}/conversations",
     
    )
response.raise_for_status()

conversations = response.json()   #  list[Conversation]# conversations  keys:conv_id,messages   

sidebar_content = []

with st.sidebar:

    if st.button("🔄 Refresh"):
    
        st.rerun()
    
    if st.button("＋ New Chat"):
    
            new_chat()
            st.rerun()
    
    st.title("Conversations")

 
    for conversation in conversations: #   conversations  keys:conv_id,messages    

        conversation_id =  conversation.get('conversation_id')
        messages = conversation.get("messages")   # messages: list[dict] with keys role,content
        last_message = messages[-1].get("content")[:30]

        #  Fetching and loading the conversation selected by user
        if st.button(last_message, key=conversation_id):
            response = requests.get(
                f"{API_URL}/get_conversation/{conversation_id}"
              )
            conversation = response.json()
            messages = conversation.get("messages",None)
            st.session_state.conversation_id = conversation_id
            st.session_state.messages = messages
            st.rerun()




# -------------------------
# Research result area
# -------------------------
research_result = st.container()

# -------------------------
# Research Input
# -------------------------
research = st.text_input("Research")

if research:
    with research_result:
        with st.chat_message("user"):
            st.write(research)

        # call API
        response = requests.post(
            f"{API_URL}/research",
            json={
                "input": research,
                "conversation_id": st.session_state.conversation_id
            }
        )
        response.raise_for_status()
        result = response.json()

        with st.chat_message("assistant"):
            st.write(result["output"])

        st.session_state.conversation_id = result["conversation_id"]
        st.session_state.messages.append(
        {
            "role": "assistant",
            "content": result["output"] 
        }
     )  
    
    


# User input placeholder 
user_input = st.chat_input("Ask ResearchOS something...")


if user_input:

    # Display user message
    with st.chat_message("user"):
        st.write(user_input)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input,
        }
    )

    # Send request to FastAPI - call LLM
    response = requests.post(
        f"{API_URL}/chat",
        json={
            "input": user_input,
            "conversation_id": st.session_state.conversation_id  
        },
    )

    response.raise_for_status()
    
    data = response.json()

    # Save conversation ID returned by backend
    st.session_state.conversation_id = data["conversation_id"]

    # Display assistant response
    with st.chat_message("assistant"):
        st.write(data["output"])

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": data["output"],
        }
    )
 
