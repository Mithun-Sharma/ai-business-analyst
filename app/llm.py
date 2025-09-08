# app/llm.py
from openai import OpenAI
import os
from app.schema import get_db_schema

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_sql(question: str) -> str:
    schema = get_db_schema()

    system_prompt = f"""
    You are an AI SQL generator for PostgreSQL.

    Use the following database schema:
    {schema}

    Rules:
    - Only use the columns and tables listed above.
    - Do not invent new columns or tables.
    - Use only SELECT queries (no INSERT/UPDATE/DELETE).
    - Prefer meaningful joins (e.g., include product_name with product_id).
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ]
    )

    sql = response.choices[0].message.content.strip()
    return sql
