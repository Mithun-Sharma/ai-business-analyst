# # streamlit_app.py
# import streamlit as st
# import requests
# import pandas as pd
# import base64
# from io import BytesIO
# from PIL import Image
# import os

# # Backend API URLs
# API_URL = os.getenv("API_URL", "http://backend:8000/ask")  # ask endpoint
# HISTORY_URL = os.getenv("HISTORY_URL", "http://backend:8000/history")  # history endpoint

# st.set_page_config(page_title="Michael – AI Business Analyst", layout="wide")

# st.title("🤖 Michael – AI Business Analyst")
# st.write("Ask me business questions in plain English and I’ll fetch insights from the database.")

# # Sidebar – Recent Questions
# st.sidebar.header("🕑 Recent Questions")
# recent_query = None
# try:
#     hist_response = requests.get(f"{HISTORY_URL}?limit=5")
#     if hist_response.status_code == 200:
#         history = hist_response.json().get("history", [])
#         for h in history:
#             if st.sidebar.button(h["question"][:60] + ("..." if len(h["question"]) > 60 else ""), key=h["id"]):
#                 recent_query = h["question"]
#     else:
#         st.sidebar.warning("⚠️ Could not load history")
# except Exception as e:
#     st.sidebar.error(f"History error: {e}")

# # Input form
# with st.form("ask_form"):
#     default_val = recent_query if recent_query else ""
#     query = st.text_input("Your question:", value=default_val, placeholder="e.g. What are the top 5 products sold last month?")
#     submitted = st.form_submit_button("Ask Michael")

# # Function to run query against backend
# def run_query(q):
#     with st.spinner("Michael is thinking..."):
#         try:
#             response = requests.post(API_URL, json={"query": q})
#             if response.status_code != 200:
#                 st.error(f"❌ Error {response.status_code}: {response.json().get('detail')}")
#             else:
#                 data = response.json()

#                 # Show SQL
#                 with st.expander("📝 SQL Generated"):
#                     st.code(data["sql"], language="sql")

#                 # Show summary
#                 st.subheader("📊 Michael’s Insight")
#                 st.write(data["summary"])

#                 # Show results table
#                 if data["results"]["rows"]:
#                     df = pd.DataFrame(data["results"]["rows"], columns=data["results"]["columns"])
#                     st.dataframe(df)
#                 else:
#                     st.warning("No results found.")

#                 # Show chart if available
#                 if data.get("chart_base64"):
#                     img_bytes = base64.b64decode(data["chart_base64"])
#                     image = Image.open(BytesIO(img_bytes))
#                     st.image(image, caption="Michael’s Chart")
#         except Exception as e:
#             st.error(f"⚠️ Exception: {str(e)}")

# # Run either recent or submitted query
# if submitted and query.strip():
#     run_query(query)
# elif recent_query:
#     run_query(recent_query)


# streamlit_app.py
import streamlit as st
import requests
import pandas as pd
import base64
from io import BytesIO
from PIL import Image
import os

# Backend API URLs
API_URL = os.getenv("API_URL", "http://backend:8000/ask")       # ask endpoint
HISTORY_URL = os.getenv("HISTORY_URL", "http://backend:8000/history")  # history endpoint

st.set_page_config(page_title="Michael – AI Business Analyst", layout="wide")

st.title("🤖 Michael – AI Business Analyst")
st.write("Ask me business questions in plain English and I’ll fetch insights from the database.")

# Sidebar – Recent Questions
st.sidebar.header("🕑 Recent Questions")
recent_query = None
try:
    hist_response = requests.get(f"{HISTORY_URL}?limit=5")
    if hist_response.status_code == 200:
        history = hist_response.json().get("history", [])
        for h in history:
            if st.sidebar.button(h["question"][:60] + ("..." if len(h["question"]) > 60 else ""), key=h["id"]):
                recent_query = h["question"]  # just store, not run
    else:
        st.sidebar.warning("⚠️ Could not load history")
except Exception as e:
    st.sidebar.error(f"History error: {e}")

# Input form
with st.form("ask_form"):
    # pre-fill with clicked sidebar query if any
    query = st.text_input(
        "Your question:",
        value=recent_query if recent_query else "",
        placeholder="e.g. What are the top 5 products sold last month?"
    )
    submitted = st.form_submit_button("Ask Michael")

# Function to run query against backend
def run_query(q):
    with st.spinner("Michael is thinking..."):
        try:
            response = requests.post(API_URL, json={"query": q})
            if response.status_code != 200:
                st.error(f"❌ Error {response.status_code}: {response.json().get('detail')}")
            else:
                data = response.json()

                # Show SQL
                with st.expander("📝 SQL Generated"):
                    st.code(data["sql"], language="sql")

                # Show summary
                st.subheader("📊 Michael’s Insight")
                st.write(data["summary"])

                # Show results table
                if data["results"]["rows"]:
                    df = pd.DataFrame(data["results"]["rows"], columns=data["results"]["columns"])
                    st.dataframe(df)
                else:
                    st.warning("No results found.")

                # Show chart if available
                if data.get("chart_base64"):
                    img_bytes = base64.b64decode(data["chart_base64"])
                    image = Image.open(BytesIO(img_bytes))
                    st.image(image, caption="Michael’s Chart")
        except Exception as e:
            st.error(f"⚠️ Exception: {str(e)}")

# Only run if user presses the button
if submitted and query.strip():
    run_query(query)
