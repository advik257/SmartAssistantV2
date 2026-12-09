from langchain_groq import ChatGroq
from app.config import GROQ_API_KEY
from app.services.rag_service import search_city

llm = ChatGroq(model="qwen/qwen3.8-27b", api_key=GROQ_API_KEY)

def city_agent(question: str) -> tuple[str, str]:
    context = search_city(question)
    prompt = f"Answer only using this context. If not in context, say not found.\nContext: {context}\nQuestion: {question}"
    ans = llm.invoke(prompt).content
    return ans, "City RAG Agent (pgvector + Cohere)"