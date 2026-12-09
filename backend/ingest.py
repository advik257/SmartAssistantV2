from app.services.rag_service import get_embedding_for_document
from app.database import get_conn

CITIES = {
    "Hyderabad": "Hyderabad is capital of Telangana. Known for Charminar, Golconda Fort, Biryani, HITEC City and IT hub.",
    "Warangal": "Warangal is historic city in Telangana. Known for Warangal Fort, Thousand Pillar Temple and Kakatiya dynasty.",
    "Mumbai": "Mumbai is financial capital of India. Known for Gateway of India, Marine Drive, Bollywood.",
    "Delhi": "Delhi is capital of India. Known for Red Fort, India Gate, Qutub Minar.",
    "Bangalore": "Bangalore is Silicon Valley of India. Known for IT companies, startups, pleasant weather.",
    "Chennai": "Chennai is capital of Tamil Nadu. Known for Marina Beach, temples, filter coffee and IT corridor.",
}

def main():
    with get_conn() as conn:
        with conn.cursor() as cur:
            for city, desc in CITIES.items():
                print(f"Embedding {city}...")
                emb = get_embedding_for_document(desc)
                cur.execute(
                    """insert into cities (city, description, embedding)
                       values (%s,%s,%s)
                       on conflict (city) do update set description=excluded.description, embedding=excluded.embedding""",
                    (city, desc, emb)
                )
        conn.commit()
    print("Cities ingested with Cohere successfully")

if __name__ == "__main__":
    main()