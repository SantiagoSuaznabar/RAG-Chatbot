from langchain_mistralai.chat_models import ChatMistralAI
# En la v0.3, esta es la ruta correcta (requiere instalar langchain==0.3.0)
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain_core.rate_limiters import InMemoryRateLimiter
from config import CHAT_MODEL, MISTRAL_API_KEY, SIMILARITY_THRESHOLD
from rag import query_collection

def get_full_prompt(vector_store_answer, query):
    formatted_context = "\n".join(f"Document:\n{doc}" for doc in vector_store_answer)
    return f"""
    Query: {query}
    Context documents below:
    START
    {formatted_context}
    END
    If the query is technical and Linux-related, use only the given documents. 
    If no information is found, say 'Sorry, there is no information about it'.
    Otherwise, answer as usual.
    """

def ask_model(query, conversation):
    vector_answer = query_collection(query)
    vs_answers = vector_answer['documents']
    vs_distances = vector_answer['distances']

    filtered_vector_answers = [doc for doc, dist in zip(vs_answers[0], vs_distances[0]) if dist <= SIMILARITY_THRESHOLD]
    
    full_prompt = get_full_prompt(filtered_vector_answers, query)
    prediction = conversation.predict(input=full_prompt)
    
    return filtered_vector_answers, prediction

def init_chatbot():
    # El RateLimiter es excelente para evitar errores 429 de Mistral durante la defensa
    rate_limiter = InMemoryRateLimiter(
        requests_per_second=1, 
        check_every_n_seconds=0.1, 
        max_bucket_size=10
    )
    
    llm = ChatMistralAI(
        model=CHAT_MODEL,
        temperature=0,
        api_key=MISTRAL_API_KEY,
        rate_limiter=rate_limiter  # Integración nativa en versiones nuevas
    )
    
    return ConversationChain(llm=llm, memory=ConversationBufferMemory())