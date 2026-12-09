from app.database import get_conn

def save_chat(username: str, question: str, answer: str, agent_used: str):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "insert into chat_history (username, question, answer, agent_used) values (%s,%s,%s,%s)",
                (username, question, answer, agent_used)
            )
        conn.commit()