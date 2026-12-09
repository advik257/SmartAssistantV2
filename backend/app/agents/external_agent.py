from app.mcp.mcp_server import get_weather, web_search
from langchain_groq import ChatGroq
from app.config import GROQ_API_KEY

llm = ChatGroq(model="qwen/qwen3.8-27b", api_key=GROQ_API_KEY)

def external_agent(question: str) -> tuple[str, str]:
    q = question.lower()
    if "weather" in q:
        # Last word is usually city: "Weather in Hyderabad" -> Hyderabad
        city = question.strip().split()[-1].strip("?.,")
        ans = get_weather(city)
        return ans, "External Agent (MCP - Weather)"
    # Otherwise web search
    raw = web_search(question)
    prompt = f"Summarize this search result in simple points:\n{raw}\nQuestion: {question}"
    ans = llm.invoke(prompt).content
    return ans, "External Agent (MCP - Tavily)"