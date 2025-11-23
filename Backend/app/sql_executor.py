# import psycopg2
# from .config import DB_HOST, DB_NAME, DB_USER, DB_PASS, DB_PORT

# def execute_sql(sql: str):

#     conn = psycopg2.connect(
#         host=DB_HOST,
#         dbname=DB_NAME,
#         user=DB_USER,           
#         password=DB_PASS,
#         port=DB_PORT,
#         sslmode="require"
#     )
#     cur = conn.cursor()

#     cur.execute(sql)
#     columns = [col[0] for col in cur.description]
#     rows = cur.fetchall()

#     conn.close()

#     return [dict(zip(columns, row)) for row in rows]


import psycopg2
from psycopg2.extras import RealDictCursor
from .config import NEON_URL

def execute_sql(sql: str):
    conn = psycopg2.connect(NEON_URL, cursor_factory=RealDictCursor)
    cur = conn.cursor()

    try:
        cur.execute(sql)
        rows = cur.fetchall()   # returns list of dicts
    except Exception as e:
        print("SQL Error:", e)
        rows = []

    conn.commit()
    cur.close()
    conn.close()

    return rows