# syntax=docker/dockerfile:1
FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy all app and (assumed) agent files
COPY . .

# Default environment variables (user may override)
ENV PYTHONUNBUFFERED=1

CMD ["python", "sales_manager_app.py"]
