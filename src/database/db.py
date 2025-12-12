import psycopg2
from psycopg2 import pool

db_pool = psycopg2.pool.SimpleConnectionPool(
    1, 20,
    user="postgres",
    password="password",
    host="127.0.0.1",
    port="5432",
    database="webservice_db"
)

def fetch_users():
    conn = db_pool.getconn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT id, name FROM users WHERE active=TRUE;")
            return cur.fetchall()
    finally:
        db_pool.putconn(conn)
# PostgreSQL connection pool
