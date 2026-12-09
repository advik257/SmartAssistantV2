import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

DATABASE_URL = os.getenv("DATABASE_URL")
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
COHERE_API_KEY = os.getenv("COHERE_API_KEY")
EMBEDDING_MODEL = "embed-english-v3.0"
EMBEDDING_DIM = 1024

if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL not found in backend/.env")
if not COHERE_API_KEY:
    raise RuntimeError("COHERE_API_KEY not found in backend/.env")