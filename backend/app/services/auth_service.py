import hashlib
import bcrypt
from app.database import get_conn

def _hash_pan(pan: str):
    return hashlib.sha256(pan.upper().strip().encode()).hexdigest()

def _mask_pan(pan: str):
    pan = pan.upper().strip()
    return "XXXXX" + pan[5:]

def register_user(username: str, password: str, city: str, pan: str):
    pwd_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "insert into users (username, password_hash, city, pan_masked, pan_hash) values (%s,%s,%s,%s,%s)",
                (username, pwd_hash, city, _mask_pan(pan), _hash_pan(pan))
            )
        conn.commit()

def login_user(username: str, password: str):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "select username, city, pan_masked, password_hash from users where username=%s",
                (username,)
            )
            row = cur.fetchone()
            if row and bcrypt.checkpw(password.encode(), row[3].encode()):
                return {"username": row[0], "city": row[1], "pan_masked": row[2]}
    return None

def get_profile(username: str):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                "select username, city, pan_masked from users where username=%s",
                (username,)
            )
            row = cur.fetchone()
            if row:
                return f"Username: {row[0]}\nCity: {row[1]}\nPAN: {row[2]}"
    return "User not found"