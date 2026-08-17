import mysql.connector
from mysql.connector import pooling
from contextlib import contextmanager
import logging

logger = logging.getLogger(__name__)

_db_pool = None

def get_db_pool():
    global _db_pool
    if _db_pool is None:
        try:
            _db_pool = pooling.MySQLConnectionPool(
                pool_name="mypool",
                pool_size=10,
                host="localhost",
                database="rooms",
                user="root",
                password="Vinith@2507,."
            )
        except Exception as e:
            logger.error("Failed to initialize MySQL pool: %s", e)
            raise e
    return _db_pool

# For backwards compatibility with direct imports
class DbPoolProxy:
    def get_connection(self):
        return get_db_pool().get_connection()

db_pool = DbPoolProxy()

@contextmanager
def get_db():
    conn = None
    cursor = None

    try:
        pool = get_db_pool()
        conn = pool.get_connection()
        cursor = conn.cursor(dictionary=True)

        yield conn, cursor

    finally:
        if cursor is not None:
            try:
                cursor.close()
            except Exception:
                pass

        if conn is not None:
            try:
                conn.close()
            except Exception:
                pass
