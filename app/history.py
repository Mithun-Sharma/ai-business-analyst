# app/history.py
from sqlalchemy import text
from app.db import engine

def log_query(question: str, sql_query: str):
    """Save a query + generated SQL into the query_history table."""
    with engine.connect() as conn:
        conn.execute(
            text("INSERT INTO query_history (question, sql_query) VALUES (:q, :s)"),
            {"q": question, "s": sql_query},
        )
        conn.commit()


def get_recent_queries(limit: int = 10):
    """Fetch the most recent queries for debugging or UI history."""
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT id, question, sql_query, created_at FROM query_history ORDER BY created_at DESC LIMIT :limit"),
            {"limit": limit},
        )
        rows = [dict(r._mapping) for r in result.fetchall()]
    return rows
