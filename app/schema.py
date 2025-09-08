# app/schema.py
from sqlalchemy import create_engine, text
import os

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL)

def get_db_schema():
    """
    Fetch schema info from Postgres and return as a string
    for LLM prompt injection.
    """
    schema_query = text("""
        SELECT table_name, column_name
        FROM information_schema.columns
        WHERE table_schema = 'public'
        ORDER BY table_name, ordinal_position;
    """)

    with engine.connect() as conn:
        rows = conn.execute(schema_query).fetchall()

    # Build dictionary {table: [columns]}
    schema_dict = {}
    for table, column in rows:
        schema_dict.setdefault(table, []).append(column)

    # Convert to readable string for GPT
    schema_str = "\n".join(
        f"- {table}({', '.join(columns)})"
        for table, columns in schema_dict.items()
    )
    return schema_str
