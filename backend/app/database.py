from psycopg_pool import ConnectionPool
from app.config import DATABASE_URL

# Lazy pool - don't connect at import time, connect only when used
_pool = None

def get_pool():
    global _pool
    if _pool is None:
        _pool = ConnectionPool(
            conninfo=DATABASE_URL,
            min_size=1,
            max_size=5,
            open=True
        )
    return _pool

def get_conn():
    return get_pool().connection()