from fastapi import APIRouter
from app.models.schemas import ChatRequest, ChatResponse
from app.agents.router import ask

router = APIRouter(prefix="/chat", tags=["chat"])

@router.post("", response_model=ChatResponse)
def chat(data: ChatRequest):
    result = ask(data.question, data.username)
    return {"answer": result["answer"], "agent_used": result["agent_used"]}