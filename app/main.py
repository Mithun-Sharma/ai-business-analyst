# app/main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.nl2sql import question_to_sql
from app.executor import execute_sql
from app.formatters import summarize_results, generate_chart
from app.history import log_query, get_recent_queries  # <-- import both

app = FastAPI(title="Michael – AI Business Analyst")

class Question(BaseModel):
    query: str

@app.post("/ask")
def ask_question(payload: Question):
    try:
        sql = question_to_sql(payload.query)
        result = execute_sql(sql)

        # ✅ Log query + SQL into DB
        log_query(payload.query, sql)

        # Format results
        summary = summarize_results(payload.query, result["columns"], result["rows"])
        chart_b64 = generate_chart(result["columns"], result["rows"])

        return {
            "question": payload.query,
            "sql": sql,
            "summary": summary,
            "results": result,
            "chart_base64": chart_b64
        }
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# Add new endpoint for history
@app.get("/history")
def fetch_history(limit: int = 10):
    """Fetch recent queries logged in DB."""
    return {"history": get_recent_queries(limit)}
