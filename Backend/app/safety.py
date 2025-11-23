def is_unsafe(sql: str) -> bool:
    sql = sql.lower().strip()
    forbidden = ["delete", "update", "insert", "truncate", "alter", "drop"]
    return any(x in sql for x in forbidden)
