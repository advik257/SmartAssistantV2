from pydantic import BaseModel, Field

class RegisterRequest(BaseModel):
    username: str = Field(min_length=3)
    password: str = Field(min_length=4)
    city: str
    pan: str = Field(min_length=10, max_length=10)

class LoginRequest(BaseModel):
    username: str
    password: str

class ChatRequest(BaseModel):
    username: str
    question: str

class ChatResponse(BaseModel):
    answer: str
    agent_used: str