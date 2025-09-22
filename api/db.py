from psycopg_pool import ConnectionPool
from .config import settings
_pool = ConnectionPool(settings.DATABASE_URL, min_size=1, max_size=8, timeout=30)

def get_pool():
    return _pool
