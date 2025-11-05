import streamlit as st
import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

st.set_page_config(page_title="🎓 Self-Disclosure Chatbot", layout="centered")
st.title("🎓 Self-Disclosure Chatbot (Groq Cloud)")

# Initialize chat history with a system message for self-disclosure behavior
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": (
                "You are a cheerful, empathetic friend. "
                "Talk naturally, share small personal stories and feelings. "
                "Ask the user questions and show understanding. "
                "Your goal is to make the user feel comfortable and engaged in a friendly chat."
            )
        }
    ]

# Display previous messages
for msg in st.session_state.messages:
    if msg["role"] != "system":  # Don't show system messages in the chat
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# User input
if prompt := st.chat_input("Type your message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.markdown(prompt)

    # Send request to Groq Cloud API
    url = "https://api.groq.com/openai/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    payload = {
        "model": "groq/compound",  # Working model
        "messages": st.session_state.messages
    }

    response = requests.post(url, headers=headers, json=payload)

    # Parse response
    try:
        data = response.json()
    except Exception:
        st.error("Invalid JSON response")
        st.text(response.text)
        st.stop()

    # Safely get assistant's reply
    reply = None
    if "choices" in data:
        reply = data["choices"][0]["message"]["content"]
    elif "data" in data:
        reply = data["data"][0]["message"]["content"]
    elif "response" in data:
        reply = data["response"]
    elif "text" in data:
        reply = data["text"]

    if not reply:
        st.error("Could not find assistant reply in response:")
        st.json(data)
        st.stop()

    st.session_state.messages.append({"role": "assistant", "content": reply})

    with st.chat_message("assistant"):
        st.markdown(reply)
