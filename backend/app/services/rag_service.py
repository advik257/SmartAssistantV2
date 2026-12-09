import cohere
from app.config import COHERE_API_KEY, EMBEDDING_MODEL
from app.database import get_conn

client = cohere.ClientV2(api_key=COHERE_API_KEY)

def get_embedding(text: str):
    res = client.embed(
        texts=[text],
        model=EMBEDDING_MODEL,
        input_type="search_query"
    )
    return res.embeddings.float[0]

def get_embedding_for_document(text: str):
    res = client.embed(
        texts=[text],
        model=EMBEDDING_MODEL,
        input_type="search_document"
    )
    return res.embeddings.float[0]

def search_city(query: str):
    q_emb = get_embedding(query)
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "select city, description from cities order by embedding <=> %s::vector limit 1",
                (q_emb,)
            )
            row = cur.fetchone()
            return f"{row[0]}: {row[1]}" if row else "No city found"