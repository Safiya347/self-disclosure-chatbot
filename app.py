import streamlit as st
from transformers import pipeline

# Title
st.title("Free Chatbot with Hugging Face")

# Load a small model from Hugging Face (distilgpt2 is lightweight and free)
@st.cache_resource
def load_model():
    return pipeline("text-generation", model="distilgpt2")

model = load_model()

# User input
user_input = st.text_input("You:", "")

if user_input:
    # Generate response
    response = model(user_input, max_length=50, do_sample=True)
    st.write("Bot:", response[0]['generated_text'])

