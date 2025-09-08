

## 🤖 Michael – AI Business Analyst
Michael is an **AI-powered Business Analyst** that translates plain English questions into SQL queries, runs them against a PostgreSQL database (Supabase), and returns insights in natural language along with tables and charts.

Built with:
- **PostgreSQL (Supabase)** for structured business data  
- **FastAPI** backend for NL → SQL processing  
- **OpenAI GPT-4o-mini** for natural language to SQL translation  
- **Streamlit** frontend for an interactive demo

It provides a FastAPI backend for NL→SQL processing and a Streamlit frontend for an interactive user experience.

---

## 🚀 Features
Translate natural language questions into SQL queries (using GPT-4o-mini).
Execute queries safely against Supabase PostgreSQL.

# Return results as:
📊 Natural language insights
📋 Tables
📈 Charts

Sidebar with Recent Questions (click to re-run).
API-first design (backend can be reused independently).

---

## 🏗️ System Architecture

+----------------+       +-----------------+       +------------------+
|   Streamlit    | <-->  |   FastAPI API   | <-->  |   PostgreSQL DB  |
|   Frontend     |       |  (NL → SQL)     |       |  (Supabase)      |
+----------------+       +-----------------+       +------------------+
        ↑                         ↑
        |                         |
        |                         |
        +------- OpenAI GPT ------+
              (SQL Generation)


---

## ⚙️ Tech Stack
Backend: FastAPI, SQLAlchemy, psycopg2
Frontend: Streamlit, Pandas, Matplotlib
Database: PostgreSQL (Supabase)
LLM: OpenAI GPT-4o-mini
Deployment: Docker + Docker Compose


---

## 📂 Project Structure

michael-backend/
│── .gitignore   
│── docker-compose.yml   # Orchestration for backend + frontend
│── requirements.txt     # Python dependencies
│── Dockerfile           # Backend Dockerfile
│── .env                 # Environment variables (DB + OpenAI key)
│── README.md            # Project documentation
│── venv/                # Virtual environment (local only)
│
├── app/                 # Backend (FastAPI)
│   ├── main.py          # FastAPI entrypoint (defines /ask endpoint)
│   ├── db.py            # DB connection + SQL executor
│   ├── llm.py           # LLM helper (schema-aware SQL generator)
│   ├── schema.py        # Reads schema from PostgreSQL
│   ├── formatter.py     # Formats results → text + chart
│   ├── executor.py      # Executes queries and returns results
│   ├── history.py       # Logs and fetches past queries
│   ├── nl2sql.py        # Natural language → SQL logic
│   ├── sql_guard.py     # Guards against unsafe SQL
│   └── __pycache__/     # Auto-generated
│
├── Data/                # deliverables folder, will be committed
│   ├── schema.sql
│   ├── sample_data.sql
│
├── streamlit_app.py     # Streamlit frontend (UI for users)


Michael also logs each query and SQL into a query history table for auditing and analytics.



---

## 🔑 Environment Variables
Create a .env file in the project root with the following:

# PostgreSQL (Supabase) connection string
- DATABASE_URL=postgresql+psycopg2://username:password@db_host:5432/db_name

# OpenAI API Key
- OPENAI_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxx

Make sure to replace the placeholders (username, password, db_host, db_name, sk-xxx) with your real credentials.


---

### ⚙️ Setup Instructions

# Clone the Repository
- git clone https://github.com/your-username/michael-ai-business-analyst.git
cd michael-ai-business-analyst


## ▶️ Running the Project

# 1️⃣ Using Docker (recommended)
Make sure you have Docker + Docker Compose installed.

- docker compose up --build

Backend runs at: http://localhost:8000
Frontend runs at: http://localhost:8501


# 2️⃣ Manual Run (Local Dev)
Install dependencies

- pip install -r requirements.txt


Run backend (FastAPI)

- uvicorn app.main:app --reload --host 0.0.0.0 --port 8000


Run frontend (Streamlit)

- streamlit run streamlit_app.py


---


## 📡 API Endpoints
POST /ask
Ask a business question.

# Request:
{
  "query": "What are the top 5 products sold last month?"
}

# Response:
{
  "question": "What are the top 5 products sold last month?",
  "sql": "SELECT ...",
  "summary": "The top 5 products last month were ...",
  "results": {
    "columns": ["product_id", "product_name", "total_sold"],
    "rows": [
      [1, "Laptop", 150],
      [2, "Phone", 120]
    ]
  },
  "chart_base64": "<image-bytes>"
}


---

## GET /history
Fetch recent queries.

# Response:
[
  {
    "id": 1,
    "question": "Top 3 customers by orders?",
    "sql": "SELECT ...",
    "created_at": "2025-09-02T12:34:56"
  },
  {
    "id": 2,
    "question": "Top 3 products by revenue?",
    "sql": "SELECT ...",
    "created_at": "2025-09-02T12:40:00"
  }
]


---

## 💡 Example Queries
Here are some ready-to-use queries you can try in the app:

# Top Products
Which are the Top 3 Best Selling Products?
What are the top 5 products sold last month?

# Customers
Top 3 Customers Order Frequency with Customers name and id?
Top 3 Customers by Payments with name and id?
Top 3 Customers by Orders with name and id?

# Revenue & Payments
What is the average order value by payment channel?
Which are the top 3 products by revenue?



---


## 📷 Screenshots
# Streamlit Frontend

# Main UI:
![alt text](<Streamlit Frontend (🤖 Michael – AI Business Analyst).png>)

# Sidebar with Recent Queries:
![alt text](<Sidebar with Recent Queries.png>)

# Generated Chart Example:
![alt text](<Generated Table Example.png>)
![alt text](<Generated Chart Example.png>)



---

## 📂 Data

This project includes a small synthetic database schema and sample dataset for demonstration and testing.  
You can find them inside the **`Data/`** folder:

- [`Data/schema.sql`](./Data/schema.sql) – Defines the PostgreSQL schema (tables, columns, relationships).
- [`Data/sample_data.sql`](./Data/sample_data.sql) – Inserts a small synthetic dataset (5 rows per table).

### How to Load the Data into PostgreSQL

If using **Supabase SQL Editor**:
1. Open the SQL editor in your Supabase project.
2. Copy & paste the contents of `schema.sql`, run it to create tables.
3. Copy & paste the contents of `sample_data.sql`, run it to populate tables.

If using **psql CLI**:
```bash
psql $DATABASE_URL -f Data/schema.sql
psql $DATABASE_URL -f Data/sample_data.sql


---


## 📜 License
This project is licensed under the MIT License – free to use and modify.

---


### 🚀 Deliverables

# When submitting this project:

    -Source Code → FastAPI backend + Streamlit frontend
    -Database Schema & Sample Dataset → Data/schema.sql, Data/sample_data.sql
    -Documentation → This README
    -Demo → Screenshots or short video showing interaction


---


## ⚠️ Limitations & Future Improvements
Current Limitations

LLM Hallucinations: The AI may occasionally generate incorrect SQL queries or summaries.

Schema Drift: If the database schema changes (new tables/columns), the AI may not adapt without a schema refresh.

SQL Safety: Guardrails are in place, but edge cases might still allow unsafe queries.

Chart Types: Currently limited to basic charts (bar/line). Complex visualizations are not supported yet.

Performance: Large datasets may slow down responses due to query + LLM processing time.


---

## Future Improvements

✅ Add schema caching & automatic refresh when the database changes.
✅ Expand charting options (pie charts, time-series, heatmaps).
✅ Introduce user authentication (e.g., only authorized users can query data).
✅ Support multiple database backends (MySQL, BigQuery, Snowflake).
✅ Add “export results” feature (CSV, Excel, PDF).
✅ Enhance prompt engineering to reduce LLM hallucinations.
✅ Add multi-turn conversation context (follow-up questions).
