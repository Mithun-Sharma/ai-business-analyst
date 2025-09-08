# app/formatters.py
import io
import base64
import pandas as pd
import matplotlib.pyplot as plt

def summarize_results(question: str, columns: list, rows: list) -> str:
    """
    Convert query results into a natural text explanation.
    """
    if not rows:
        return f"I couldn’t find any data for: '{question}'."

    # Convert rows to DataFrame for easier handling
    df = pd.DataFrame(rows, columns=columns)

    # Example summarization logic
    if "total" in " ".join(columns).lower() or "sum" in " ".join(columns).lower():
        top_row = df.iloc[0]
        return f"The top result for '{question}' is {top_row[columns[0]]} with {top_row[columns[1]]}."
    elif len(df) <= 5:
        return f"For '{question}', here are the results: " + ", ".join(
            [f"{row[columns[0]]}: {row[columns[1]]}" for _, row in df.iterrows()]
        )
    else:
        return f"I found {len(df)} rows for '{question}'. Here are the first few: " + str(df.head().to_dict(orient="records"))

def generate_chart(columns: list, rows: list, chart_type="bar") -> str:
    """
    Generate a simple chart and return as base64 string.
    """
    if not rows or len(columns) < 2:
        return None

    df = pd.DataFrame(rows, columns=columns)

    plt.figure(figsize=(6,4))
    if chart_type == "bar":
        plt.bar(df[columns[0]], df[columns[1]])
        plt.xlabel(columns[0])
        plt.ylabel(columns[1])
        plt.title("Chart of " + columns[0] + " vs " + columns[1])
    elif chart_type == "line":
        plt.plot(df[columns[0]], df[columns[1]], marker="o")
        plt.xlabel(columns[0])
        plt.ylabel(columns[1])
        plt.title("Trend of " + columns[0] + " vs " + columns[1])

    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()

    # Save to bytes and encode as base64 for API response
    img_bytes = io.BytesIO()
    plt.savefig(img_bytes, format="png")
    img_bytes.seek(0)
    base64_str = base64.b64encode(img_bytes.read()).decode("utf-8")
    plt.close()
    return base64_str
