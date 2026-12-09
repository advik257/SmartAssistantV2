from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from app.agents.profile_agent import profile_agent
from app.agents.city_agent import city_agent
from app.agents.external_agent import external_agent
from app.services.chat_service import save_chat

class State(TypedDict):
    question: str
    username: str
    answer: str
    agent_used: str

def profile_node(state: State):
    ans, agent = profile_agent(state["username"])
    return {"answer": ans, "agent_used": agent}

def city_node(state: State):
    ans, agent = city_agent(state["question"])
    return {"answer": ans, "agent_used": agent}

def external_node(state: State):
    ans, agent = external_agent(state["question"])
    return {"answer": ans, "agent_used": agent}

def router(state: State):
    q = state["question"].lower()
    if any(w in q for w in ["my pan", "my profile", "my details", "my username", "my city", "pan number"]):
        return "profile"
    if any(w in q for w in ["weather", "news", "latest", "today", "price", "stock"]):
        return "external"
    return "city"

def build_graph():
    g = StateGraph(State)
    g.add_node("profile", profile_node)
    g.add_node("city", city_node)
    g.add_node("external", external_node)
    g.add_conditional_edges(START, router, {"profile": "profile", "city": "city", "external": "external"})
    g.add_edge("profile", END)
    g.add_edge("city", END)
    g.add_edge("external", END)
    return g.compile()

def ask(question: str, username: str):
    graph = build_graph()
    result = graph.invoke({"question": question, "username": username})
    save_chat(username, question, result["answer"], result["agent_used"])
    return result