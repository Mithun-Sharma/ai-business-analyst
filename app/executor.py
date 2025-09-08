# app/executor.py
from app.db import run_sql_query

def execute_sql(sql: str):
    rows, columns = run_sql_query(sql)
    return {
        "sql": sql,
        "columns": columns,
        "rows": rows   # <-- already list of dicts
    }


from app.db import run_sql_query
from app.sql_guard import is_safe_select

def execute_sql(sql: str):
    if not is_safe_select(sql):
        raise ValueError("Unsafe SQL detected!")
    rows, columns = run_sql_query(sql)
    return {
        "sql": sql,
        "columns": columns,
        "rows": rows
    }
