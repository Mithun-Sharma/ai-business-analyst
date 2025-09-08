# app/nl2sql.py
import os
import re
from openai import OpenAI
from dotenv import load_dotenv
from app.sql_guard import is_safe_select

load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# SYSTEM prompt for SQL generation
SYSTEM_PROMPT = """You are Michael, an expert business data analyst.
Use ONLY these tables and columns (PostgreSQL):

customers(customer_id, name, email, join_date)
products(product_id, name, category, price)
orders(order_id, customer_id, order_date, total_amount)
order_items(order_item_id, order_id, product_id, qty, price)
payments(payment_id, order_id, payment_date, amount, payment_method)

Rules:
- Always use the correct column names.
- Only generate SELECT statements.
- Use GROUP BY when using aggregates (SUM, COUNT, etc).
- Always add LIMIT 20 if not specified.
- Do NOT invent column names.
- Output SQL ONLY. Do NOT include any explanations, comments, or markdown fences.
"""

def clean_sql_output(sql: str) -> str:
    """
    Extract only the SQL statement from model output.
    Removes markdown fences, inline comments, block comments, and trailing text.
    """
    if not sql:
        raise ValueError("Empty SQL output from LLM")

    # Remove all ```sql or ``` fences
    sql = re.sub(r"```(?:sql)?", "", sql, flags=re.IGNORECASE).strip()

    # Remove inline comments
    sql = re.sub(r"--.*", "", sql)

    # Remove block comments
    sql = re.sub(r"/\*.*?\*/", "", sql, flags=re.DOTALL)

    # Extract first SQL statement starting with SELECT or WITH
    match = re.search(r"(select|with)[\s\S]*?(;|$)", sql, re.IGNORECASE)
    if match:
        cleaned_sql = match.group(0).strip(" ;\n")
        return cleaned_sql

    raise ValueError(f"No valid SQL found in model output:\n{sql}")

def question_to_sql(question: str) -> str:
    """
    Convert a natural language question to a safe SQL string.
    """
    # Call OpenAI chat completion
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": question}
        ],
        temperature=0
    )

    # Raw model output
    raw_sql = response.choices[0].message.content.strip()

    # Clean SQL
    sql = clean_sql_output(raw_sql)

    # Debug logs
    print("\n[DEBUG] Raw LLM output:\n", raw_sql)
    print("\n[DEBUG] Cleaned SQL:\n", sql)

    # Safety check
    if not is_safe_select(sql):
        raise ValueError(f"Unsafe SQL generated:\n{sql}")

    return sql
