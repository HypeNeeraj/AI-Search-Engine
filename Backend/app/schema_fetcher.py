# import psycopg2
# from .config import DB_HOST, DB_NAME, DB_USER, DB_PASS, DB_PORT

# def fetch_schema():
#     conn = psycopg2.connect(
#         host=DB_HOST,
#         dbname=DB_NAME,
#         user=DB_USER, 
#         password=DB_PASS,
#         port=DB_PORT,
#         sslmode="require"
#     )
#     cur = conn.cursor()

#     cur.execute("""
#         SELECT table_name, column_name
#         FROM information_schema.columns
#         WHERE table_schema='public'
#         ORDER BY table_name, ordinal_position;
#     """)

#     schema = {}
#     for table, column in cur.fetchall():
#         schema.setdefault(table, []).append(column)

#     conn.close()
#     return schema

import psycopg2
from .config import NEON_URL

def fetch_schema():
    conn = psycopg2.connect(NEON_URL
    )

    cur = conn.cursor()

    # Fetch all table names
    cur.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public'
        ORDER BY table_name;
    """)
    tables = cur.fetchall()

    schema = {}

    # Fetch columns for each table
    for (table_name,) in tables:
        cur.execute(f"""
            SELECT column_name 
            FROM information_schema.columns
            WHERE table_name = '{table_name}'
            ORDER BY ordinal_position;
        """)
        cols = [row[0] for row in cur.fetchall()]
        schema[table_name] = cols

    cur.close()
    conn.close()

    return schema

