# RAG Chatbot

A Retrieval-Augmented Generation (RAG) chatbot built with Python and Streamlit. 

## Setup and Configuration

Before running the application, you need to configure your environment variables and set up the local storage for the vector database.

### 1. API Key Configuration


1. Navigate to the `.streamlit/` directory.
2. Open the `secrets.toml` file (or rename the provided sample file to `secrets.toml`).
3. Replace the placeholder values with your real API keys.

```toml
# .streamlit/secrets.toml
# Replace this with your actual API key
MISTRAL_API_KEY = ""
```

### 2.- Create the Vector Store Directory

The local vector database files can be quite large and are excluded from version control via .gitignore. You will need to manually create/add the directory with the data.

Currently works with `vector_store` at the root directory, can be changed in the `config.py` file.

### 3.- Install the Dependencies

```bash
pip install -r requirements.txt
```

### 4.- How to Run

Locally:
```bash
streamlit run main.py
```

Docker:
```bash
docker build -t rag-chatbot .
docker run -p 8501:8501 rag-chatbot
```