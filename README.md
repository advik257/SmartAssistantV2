# 🤖 SmartAssistant Pro

A real-time, multi-agent AI assistant with login, profile management, semantic city search, and live external tools.

Built with **React + Tailwind CSS** (Frontend), **FastAPI + LangGraph** (Backend), **Postgres + pgvector** (Database), **Cohere Embeddings**, **Groq LLM**, and **MCP Tools**.

---

## ✨ What It Does

| User Asks | Agent Used | Data Source |
| :--- | :--- | :--- |
| `What is my PAN?` / `My profile?` | **Profile Agent** | Postgres SQL — exact facts |
| `Tell about Hyderabad` | **City RAG Agent** | pgvector + Cohere Embeddings — semantic search |
| `Weather in Hyderabad` / `Latest AI news` | **External Agent** | MCP Server — Open-Meteo + Tavily live search |

### Key Features
- 🔐 **Login / Register** — username, city, PAN
- 🛡️ **PAN Security** — only masked PAN (`XXXXX1234F`) stored + SHA256 hash for lookup. Plain PAN never stored.
- 🧠 **Multi-Agent Routing** — LangGraph router decides which agent answers
- 🔍 **RAG Search** — city descriptions stored as Cohere embeddings in pgvector, searched with `<=>` cosine distance
- 🌐 **MCP Tools** — `get_weather` + `web_search` exposed as MCP tools
- 💬 **Chat History** — every question, answer, and agent used saved in Postgres
- ⚡ **Separated Architecture** — Frontend never touches DB, Backend never renders UI

---

## 🏗️ Architecture
---> Profile Agent (SQL)       -> Postgres: users table
---> City RAG Agent (pgvector) -> Postgres: cities table + Cohere
---> External Agent (MCP)      -> MCP Server: get_weather, web_search
Postgres (Supabase) + pgvector


### Why This Split?
- **PAN / Profile = Exact facts** → SQL is 100% correct. Embeddings would hallucinate.
- **City description = Meaning** → User can ask in different words. Embeddings handle that.
- **Weather / News = Live data** → Should not be in DB. Fetch via MCP at runtime.

---

## 📁 Project Structure
smartassistantV2/
├── backend/
│ ├── app/
│ │ ├── main.py -> FastAPI entry, CORS, routers
│ │ ├── config.py -> Loads .env
│ │ ├── database.py -> Postgres connection pool
│ │ ├── models/schemas.py -> Pydantic: Register, Login, Chat
│ │ ├── services/
│ │ │ ├── auth_service.py -> register, login, hash PAN, bcrypt
│ │ │ ├── rag_service.py -> Cohere embeddings + pgvector search
│ │ │ └── chat_service.py -> save chat history
│ │ ├── agents/
│ │ │ ├── router.py -> LangGraph Router + StateGraph
│ │ │ ├── profile_agent.py -> SQL Agent
│ │ │ ├── city_agent.py -> RAG Agent
│ │ │ └── external_agent.py-> MCP Agent
│ │ ├── mcp/mcp_server.py -> get_weather + web_search (MCP Tools)
│ │ └── api/
│ │ ├── auth.py -> POST /auth/register, /auth/login
│ │ └── chat.py -> POST /chat
│ ├── schema.sql -> users, cities, chat_history
│ ├── ingest.py -> Put city data into pgvector
│ ├── requirements.txt
│ └── .env -> DATABASE_URL, GROQ, COHERE, TAVILY (never commit)
│
├── frontend/
│ ├── src/
│ │ ├── App.jsx
│ │ ├── pages/Login.jsx -> Login + Register form
│ │ ├── pages/Chat.jsx -> ChatGPT-style UI
│ │ └── api/client.js -> axios calls to FastAPI
│ ├── vite.config.js
│ └── package.json
│
├── .gitignore
└── README.md

---

## 🗄️ Database Schema (Supabase Postgres)

```sql
create extension if not exists vector;

create table users (
  id bigserial primary key,
  username text unique not null,
  password_hash text not null,   -- bcrypt
  city text not null,
  pan_masked text not null,      -- XXXXX1234F
  pan_hash text unique not null, -- SHA256
  created_at timestamptz default now()
);

create table cities (
  id bigserial primary key,
  city text unique not null,
  description text not null,
  embedding vector(1024)         -- Cohere embed-english-v3.0
);

create table chat_history (
  id bigserial primary key,
  username text not null,
  question text not null,
  answer text not null,
  agent_used text not null,
  created_at timestamptz default now()
);