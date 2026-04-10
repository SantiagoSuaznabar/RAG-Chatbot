import chromadb
from mistralai import Mistral
from config import EMBEDDING_MODEL, MISTRAL_API_KEY, CHROMA

chroma_client = chromadb.PersistentClient(path=CHROMA)
collection = chroma_client.get_collection(name="linux_db_600_90")

mistral_client = Mistral(MISTRAL_API_KEY)

def get_embedding(chunk):
    embeddings_batch_response = mistral_client.embeddings.create(
        model=EMBEDDING_MODEL,
        inputs=chunk
    )
    return embeddings_batch_response.data[0].embedding

def query_collection(prompt):
    prompt_embedding = get_embedding(prompt)
    result = collection.query(
        query_embeddings=prompt_embedding,
        n_results=10
    )
    return result