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

conversations = response.json()  # conversations : list[dict[str, Any]]  keys: conversation_id and messages   

sidebar_content = []

with st.sidebar:

    if st.button("🔄 Refresh"):
    
        st.rerun()
    
    if st.button("＋ New Chat"):
    
            new_chat()
            st.rerun()
    
    st.title("Conversations")

 
    for conversation in conversations:  #list[dict]  keys :role/content

        conversation_id =  conversation.get('conversation_id')
        session = conversation.get("messages")   # messages: list[dict] with keys role,content

        last_message = session[-1].get("content")[:30]
        sidebar_content.append(last_message)

        if st.button(last_message, key=conversation_id):

            st.session_state.conversation_id = conversation_id
            st.session_state.messages = session

            st.rerun()



#-------------------------
# Research Input
#-------------------------

research = st.text_input("research")

if research:
    
    # Display user message
    with st.chat_message("user"):
        st.write(research)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": research,
        }
    )

    # Send request to FastAPI - call LLM
    response = requests.post(
        f"{API_URL}/research",
        json={
            "input": research,
            "conversation_id": st.session_state.conversation_id  if st.session_state.conversation_id   else "1"
        }
    )

    response.raise_for_status()
    
    result = response.json()


    # Display assistant response
    with st.chat_message("assistant"):
        st.write(result)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": result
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
 







 #self.history: dict[str, list[dict]] = defaultdict(list) for message in messages message['content]


# if "conversation_id" not in st.session_state:
#     st.session_state.conversation_id = None





# # Floating bottom container area
# with st.container():
#     col1, col2 = st.columns([7, 2])
#     with col1:
#             # Main prompt execution
#             user_input = st.chat_input("Type your message here...")
    
#     with col2:
#         # Attachment button right next to chat input
#         st.file_uploader(
#                 "Attach document", 
#                 type=["pdf", "txt"], 
#                 label_visibility="visible"
#              )
#         #st.button("upload file")
#         # with st.popover("📎 Upload a file "):
#         #     uploaded_file = st.file_uploader(
#         #         "Attach document", 
#         #         type=["pdf", "txt"], 
#         #         label_visibility="visible"
#         #     )
    


# st.sidebar.write("Settings")

# Conversations = st.sidebar.selectbox(
#     "Model",
#     ["Model A", "Model B", "Model C"]
# )

# # st.sidebar.checkbox()
# # st.checkbox(),
# # st.toggle(), st.radio(), st.selectbox(), st.multiselect(), st.select_slider().
# chosen = st.sidebar.radio(
#         'Select your Team',
#         ("Gryffindor", "Ravenclaw", "Hufflepuff", "Slytherin"))
# # st.write(f"You are in {chosen} house!")




# Define pages pointing to target scripts or python functions
# home_page = st.Page("views/home.py", title="Home", icon="🏠", default=True)
# analytics_page = st.Page("views/analytics.py", title="Analytics", icon="📊")
# admin_page = st.Page("views/admin.py", title="Admin Panel", icon="⚙️")

# # Group pages into custom sidebar sections
# pg = st.navigation({
#     "General": [home_page, analytics_page],
#     "Management": [admin_page]
# })

# # Execute the selected page logic
# pg.run()


# Toggle returns a boolean (True/False)
# show_content = st.toggle("Show extra settings")