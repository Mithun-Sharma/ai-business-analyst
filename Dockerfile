# Use slim Python image
FROM python:3.11-slim

# Set work directory
WORKDIR /app

# Install system dependencies for psycopg2 & matplotlib
RUN apt-get update && apt-get install -y \
    libpq-dev gcc build-essential libfreetype6-dev libpng-dev libblas-dev liblapack-dev gfortran \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy project files
COPY . .

# Expose ports for FastAPI (8000) and Streamlit (8501)
EXPOSE 8000 8501

# Default command overridden by docker-compose
CMD ["bash"]
