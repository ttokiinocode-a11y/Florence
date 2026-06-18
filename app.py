import streamlit as st
from florence import chat

st.set_page_config(
    page_title="Florence",
    page_icon="🌿",
    layout="centered"
)

st.markdown("""
<style>
    .stApp {
        background-color: #F5F0E8 !important;
    }
    .stApp * {
        color: #3a3530 !important;
    }
    .stChatMessage[data-testid="stChatMessageUser"] {
        background-color: #7A9E8E !important;
        border-radius: 18px 4px 18px 18px !important;
    }
    .stChatMessage[data-testid="stChatMessageUser"] * {
        color: #F5F0E8 !important;
    }
    .stChatMessage[data-testid="stChatMessageAssistant"] {
        background-color: #ffffff !important;
        border-radius: 4px 18px 18px 18px !important;
        border: 0.5px solid #D6CFC0 !important;
    }
    .stChatInputContainer {
        background-color: #EDE7DB !important;
        border-top: 0.5px solid #D6CFC0 !important;
    }
    .stChatInput textarea {
        color: #3a3530 !important;
        background-color: #F5F0E8 !important;
        border: 1.5px solid #7A9E8E !important;
        border-radius: 24px !important;
    }
    .stChatInput textarea:focus {
        border-color: #7A9E8E !important;
        box-shadow: 0 0 0 2px #C8DDD6 !important;
        outline: none !important;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("## 🌿 Florence")
st.markdown("*Ta mentor en soins infirmiers*")
st.divider()

if "messages" not in st.session_state:
    st.session_state.messages = []
    with st.chat_message("assistant"):
        st.write("Bonjour ! Je suis Florence, ta mentor en soins infirmiers. Je suis là pour t'aider à réviser, pratiquer des cas cliniques ou répondre à tes questions. Par où veux-tu commencer ? 🌿")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if prompt := st.chat_input("Écris ton message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Florence réfléchit..."):
            reponse = chat(prompt)
        st.write(reponse)

    st.session_state.messages.append({"role": "assistant", "content": reponse})