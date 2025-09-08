# app/sql_guard.py

def is_safe_select(sql: str) -> bool:
    sql_lower = sql.strip().lower()
    
    # Allow SELECT and WITH ... SELECT
    if not (sql_lower.startswith("select") or sql_lower.startswith("with")):
        return False

    # Disallow dangerous operations
    banned = ["insert", "update", "delete", "drop", "alter", "create"]
    return not any(b in sql_lower for b in banned)
