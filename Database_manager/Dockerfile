# Lightweight Python base image
FROM python:3.13-slim

# Set working directory
WORKDIR /app

# Install dependencies first (better caching)
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copy ETL code
COPY . .

# Default command to run ETL
CMD ["python", "file_processor.py"]