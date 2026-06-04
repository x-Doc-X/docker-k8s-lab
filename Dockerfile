# ============================================================
# Dockerfile
# Purpose  : Containerise Python Flask web application
# Author   : Maurice Kumar
# ============================================================

# Base image
FROM python:3.11-slim

# Set working directory inside container
WORKDIR /app

# Copy dependencies first (layer caching optimisation)
COPY app/requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY app/ .

# Expose port
EXPOSE 5000

# Run the application
CMD ["python", "app.py"]