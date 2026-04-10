import streamlit as st

CHAT_MODEL = "mistral-large-2411"
EMBEDDING_MODEL = "mistral-embed"
MISTRAL_API_KEY = st.secrets["MISTRAL_API_KEY"]
CHROMA = "./vector_store"
SIMILARITY_THRESHOLD = 0.50